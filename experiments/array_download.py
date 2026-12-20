"""Optional partial download from the public S09 archive. Use an external directory."""
import argparse
import hashlib
import io
import subprocess
from pathlib import Path

import h5py
import numpy as np

URL = "https://libdrive.ethz.ch/public.php/dav/files/teraP2NGnZWWSAi/Recordings/"
BLOCK = 262144


class Archive(io.RawIOBase):
    """Provide h5py with seekable HTTP range reads and prefetch adjacent chunks."""

    def __init__(self, filename):
        self.url = URL+filename
        self.pos = self.size = 0
        self.cache = {0: self.fetch(0, BLOCK)}
        self.audio = []

    def fetch(self, pos, size):
        end = pos+size-1
        raw = subprocess.check_output([
            "curl", "-fsSL", "--retry", "3", "--max-time", "180", "--max-filesize",
            str(size), "--range", f"{pos}-{end}", "--dump-header", "-", self.url])
        headers, data = raw[:-size].lower().splitlines(), raw[-size:]
        prefix = f"content-range: bytes {pos}-{end}/".encode()
        matches = [line for line in headers if line.startswith(prefix)]
        if len(matches) != 1 or len(data) != size:
            raise OSError("Archive does not support requested byte range")
        self.size = int(matches[0][len(prefix):])
        return data

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        self.pos = (0, self.pos, self.size)[whence]+offset
        return self.pos

    def readinto(self, buf):
        start, stop = self.pos, min(self.pos+len(buf), self.size)
        if start >= stop:
            return 0
        for offset, data in self.audio:
            if offset <= start and stop <= offset+len(data):
                buf[:stop-start] = data[start-offset:stop-offset]
                self.pos = stop
                return stop-start
        while self.pos < stop:
            base = self.pos//BLOCK*BLOCK
            if base not in self.cache:
                self.cache[base] = self.fetch(base, min(BLOCK, self.size-base))
            piece = self.cache[base][self.pos-base:stop-base]
            i = self.pos-start
            buf[i:i+len(piece)] = piece
            self.pos += len(piece)
        return stop-start

    def minute(self, channel, start):
        chunks = []
        for j in range(start, start+60):
            info = channel.id.get_chunk_info_by_coord((j*100000,))
            p = info.byte_offset
            chunks.append((p, p+info.size))
        spans = []
        for left, right in sorted(chunks):
            if spans and left-spans[-1][1] <= 100000:
                spans[-1][1] = right
            else:
                spans.append([left, right])
        self.audio = [(p, self.fetch(p, q-p)) for p, q in spans]
        samples = channel[start*100000:(start+60)*100000]
        self.audio.clear()
        return samples


def download(root, transfer):
    root.mkdir(exist_ok=True, parents=True)
    manifest = Path(__file__).with_name("array-pace.sha256")
    for line in manifest.read_text().splitlines():
        digest, key = line.split()
        stem, buoy, start, _ = key.split("_")
        if stem.startswith("2023-12-15") == transfer:
            continue
        target = root/(key+".npy")
        if target.exists():
            continue
        archive = Archive(stem+".hdf5")
        with h5py.File(archive, "r") as f:
            group = f[f"recorders/Rec-{buoy}/channels"]
            x = np.asarray([archive.minute(group["Tetra-"+c], int(start))
                            for c in ("A", "B", "C", "Top")], dtype="<f4")
        if hashlib.sha256(x.tobytes()).hexdigest() != digest:
            raise ValueError(f"Unexpected sample checksum for {key}")
        with target.open("xb") as out:
            np.save(out, x, allow_pickle=False)
        print(key, "verified", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--transfer", action="store_true")
    args = parser.parse_args()
    download(args.root, args.transfer)
