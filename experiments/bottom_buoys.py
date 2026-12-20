"""Look for the December 19 intermediate arrival using five other pulse times."""
import argparse
import hashlib
import io
import subprocess
from pathlib import Path

import h5py
import numpy as np
from scipy import signal, ndimage

FILE = "2023-12-19--21-55-13--01-42-19.hdf5"
URL = "https://libdrive.ethz.ch/public.php/dav/files/teraP2NGnZWWSAi/Recordings/"
SHA = {
    "A": "9f139fd56db7b399c0a8fe2397605c038fc69922749a580f5e8bfab753bea7a3",
    "B": "293c5b9eba6d66f7282fdd0c657d6698df3387a551819dd3ea7850fa5c858b52",
    "C": "cec60c4f59173d05afec647509bac2d1558cf4daeb834295758cea457663d184",
    "D": "734142054bd92f35986e260b2b36b83b1e42ab2fc9f38d9586cf98f4e6b9e5a6",
}
# Reference train B from path 2578. Convert 50 kHz ticks after 22:00
# to 100 kHz ticks after the start of the buoy excerpt (22:09:25).
TRAIN = 2*np.array([28686324, 28719395, 28753090, 28788276, 28863381])-56500000
INTERMEDIATE = 2*28824981-56500000


class RangeFile(io.RawIOBase):
    """Read only the needed parts of the public 25 GB recording via curl."""

    def __init__(self):
        self.pos = 0
        self.blocks = {}

    def seek(self, offset, whence=0):
        self.pos = (0, self.pos, 25217091972)[whence]+offset
        return self.pos

    def tell(self):
        return self.pos

    def readinto(self, buf):
        start = self.pos
        while self.pos < start+len(buf):
            i, j = divmod(self.pos, 262144)
            if i not in self.blocks:
                lo = i*262144
                hi = min(25217091972, lo+262144)-1
                raw = subprocess.check_output([
                    "curl", "-fsSL", "--retry", "2", "--max-time", "120",
                    "--max-filesize", str(hi-lo+1), "--range", f"{lo}-{hi}", URL+FILE])
                if len(raw) != hi-lo+1:
                    raise OSError("Expected a complete byte range")
                self.blocks[i] = raw
            data = self.blocks[i][j:j+len(buf)-(self.pos-start)]
            if not data:
                break
            buf[self.pos-start:self.pos-start+len(data)] = data
            self.pos += len(data)
        return self.pos-start


def test(key, x):
    if hashlib.sha256(x.tobytes()).hexdigest() != SHA[key]:
        raise ValueError(f"Check input slice Rec-{key}")
    sos = signal.butter(4, [4000, 20000], "bandpass", fs=100000, output="sos")
    y = signal.sosfilt(sos, x)
    rms = np.sqrt(np.maximum(ndimage.uniform_filter1d(y*y, 50), 0))
    ratio = rms/np.median(rms)
    peaks = np.flatnonzero((ratio >= 4) & (ratio == ndimage.maximum_filter1d(ratio, 601)))
    choices = []
    for anchor in peaks[abs(peaks-TRAIN[3]) <= 500000]:
        offset = anchor-TRAIN[3]
        delta = np.min(abs(peaks[:, None]-(TRAIN+offset)), axis=0)
        if max(delta) <= 400:
            choices.append((max(delta), sum(delta), offset))
    print("Rec-"+key, len(peaks), "peaks", len(choices), "matches")
    if not choices:
        return False
    worst, total, shift = min(choices)
    others = sum(abs(v-shift) > 2500 for _, _, v in choices)
    print("shift ms", shift/100, "max error ms", worst/100, "alternatives", others)
    values = []
    for delay in range(-100, 101, 20):
        target = INTERMEDIATE+shift+delay*100
        found = peaks[abs(peaks-target) <= 400]
        values.append(max(ratio[found], default=0))
        if delay == 0:
            print("central ms from slice start", found/100)
    center = values.pop(5)
    print("central RMS/background", round(center, 3), "control peaks", np.round(values, 3))
    return others == 0 and np.count_nonzero(values) < 5 and center > np.median(values)


def travel_check(root, f):
    meta = (root/"channels.yaml").read_bytes()
    if hashlib.sha256(meta).hexdigest() != (
            "3b9e4a5b7bb103950e2899683c5d6cd2cb69a518d9dfeb36ef705570c1d82744"):
        raise ValueError("Check channels.yaml")
    lines = meta.decode().split("hydrophone_id: A1")[1].split("position_m:")[1].splitlines()
    ref = np.array([float(line.split()[1]) for line in lines[1:4]])
    for label in SHA:
        track = f[f"recorders/Rec-{label}/track"]
        pos = np.column_stack([track[axis][852:874] for axis in "xyz"])
        radius = np.max(np.linalg.norm(pos-ref, axis=1))
        print("Rec-"+label, "allowance s", round((radius+50)/1400+.03, 3))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--remote", action="store_true", help="fetch public HDF5 ranges")
    parser.add_argument("--bounds", action="store_true", help="also read channels.yaml and buoy tracks")
    opts = parser.parse_args()
    with h5py.File(RangeFile() if opts.remote else opts.root/FILE, "r") as f:
        if opts.bounds:
            travel_check(opts.root, f)
        n = 0
        for label in SHA:
            data = f[f"recorders/Rec-{label}/channels/Tetra-A"][85200000:87400000]
            n += test(label, np.asarray(data, dtype="<f4"))
        print("corroborating buoys", int(n))
