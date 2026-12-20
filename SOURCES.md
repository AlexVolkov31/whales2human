# Sources and researcher credits

This is the ledger for the work published here. The original researchers collected or released the data. The predictions, selection rules, comparisons and mistakes in this repository belong to the reanalysis. A source credit implies no endorsement.

**Every PR updates the [use log](#use-log)**, including replications, negative findings, corrections and documentation changes. Cite the source IDs in the experiment log and link to individual entries in the report. When citing a result elsewhere, cite the original data team and paper alongside the relevant version of this project.

## Use log

| Date | Owner and PR | Work | Sources and use |
| --- | --- | --- | --- |
| 2026-12-20 | @DenisSergeevitch · launch | [W01](discoveries/closing.md), [F03](theories/failed/one-click-left.md) | [S01](#s01-dominica-dialogues)–[S05](#s05-birth-encounter) · Inter-click intervals for the ending rules |
| 2026-12-20 | @DenisSergeevitch · launch | [W02](discoveries/dive.md), [F02](theories/failed/descent-command.md) | [S01](#s01-dominica-dialogues), [S06](#s06-depth-and-posture) · Roles, onset times, depth and pitch |
| 2026-12-20 | @DenisSergeevitch · launch | [F04](theories/failed/dive-state.md) | [S01](#s01-dominica-dialogues), [S06](#s06-depth-and-posture) · Archived development and holdout comparison of coda type with dive state |
| 2026-12-20 | @DenisSergeevitch · launch | [W03](discoveries/paired-starts.md) | [S01](#s01-dominica-dialogues), [S04](#s04-may-recordings) · Paired starts, May audio reassignment |
| 2026-12-20 | @DenisSergeevitch · launch | [W04](discoveries/fourth-click.md) | [S01](#s01-dominica-dialogues)–[S05](#s05-birth-encounter), [S07](#s07-wham-clips) · Openings, lengths and an overlapping call correction |
| 2026-12-20 | @DenisSergeevitch · launch | [F01](theories/failed/rapid-invitation.md) | [S08](#s08-hawaiian-array), [S09](#s09-whalesonic), [S10](#s10-crow-study) · Field audio and methodological inspiration |
| 2026-12-20 | @DenisSergeevitch · launch | [Current theories](theories/current/) and [README](README.md) | S01–S10 as linked above, [S11](#s11-cover) for artwork |
| 2026-12-20 | @DenisSergeevitch · direct maintainer update | [Agent instructions and cover](LOG.md#contributions) | [S11](#s11-cover) · Restored the illustration for high-density displays. [S12](#s12-autoresearch) · Adapted the research loop for agents. No new whale data. |
| 2026-12-20 | @AlexVolkov31 · [PR #134](https://github.com/DenisSergeevitch/whales2human/pull/134) | [T-134 · Ornament timing on other days](theories/current/ornament-clock.md) | [S01](#s01-dominica-dialogues), [S04](#s04-may-recordings), [S05](#s05-birth-encounter) · S01 binary flags and selected dialogue tags outside 061b. S04 first sheets and S05 segment timing as separate structural proxies. No source tables or audio. |
| 2026-12-20 | @vezmenov · [PR #1](https://github.com/DenisSergeevitch/whales2human/pull/1) | [T01 / F05](theories/failed/fast-listener.md) | Reuse [S01](#s01-dominica-dialogues) dialogue roles, starts and click gaps with [S06](#s06-depth-and-posture) v2 pressure and pitch from the [W02 inputs](experiments/README.md#dive-forecasts). [Listener replay](experiments/README.md#listener-depth) selects one tag per development date, forecasts 20 s depth changes and checks alternate tags, movement and interleaving. No new data. |
| 2026-12-20 | @vezmenov · [PR #11](https://github.com/DenisSergeevitch/whales2human/pull/11) | [T-11](theories/failed/overlap.md) | Reuse [S01](#s01-dominica-dialogues) dialogues and [S04](#s04-may-recordings) worksheets from [W03](discoveries/paired-starts.md) sources for within-call timing and role assignments. Use [S05](#s05-birth-encounter) Haifa annotations from [W01](discoveries/closing.md) for a separate segment-local overlap comparison. No new data. |
| 2026-12-20 | @vezmenov · [#29](https://github.com/DenisSergeevitch/whales2human/pull/29) | [T02](theories/current/array-pace.md) | Reuse the [S09](#s09-whalesonic) archive from F01. Select six dates, extract four-channel pulses on two buoys, match by delays and forecast gaps. |
| 2026-12-20 | @vezmenov · [#37](https://github.com/DenisSergeevitch/whales2human/pull/37) | [T-37](theories/current/entry-motion.md) | Reuse [S01](#s01-dominica-dialogues) and [S06](#s06-depth-and-posture) from W02. Add 10 Hz acceleration differences and the sw103a motion file. Match [S19A](#s19a-retagged-deployment) sw103a starts from [#19](https://github.com/DenisSergeevitch/whales2human/pull/19) to the same deployment. |
| 2026-12-20 | @vezmenov · [#43](https://github.com/DenisSergeevitch/whales2human/pull/43) | [W03](theories/failed/vertical-order.md) | Use [S06](#s06-depth-and-posture) v2 deployment 1 WAVs for a separate April 2018 timing check. Compute cross-channel delays, physical bounds and train assignments. |
| 2026-12-20 | @vezmenov · [#55](https://github.com/DenisSergeevitch/whales2human/pull/55) | [T02](theories/current/pacific-arrival.md) | Reuse [S08](#s08-hawaiian-array) from F01 on nine other dates. Match the survey workbook to 29 one-minute files, assign paths by delay and forecast acoustic arrivals. |
| 2026-12-20 | @vezmenov · [#58](https://github.com/DenisSergeevitch/whales2human/pull/58) | [T-58](theories/current/spectral-entry.md) | Reuse [S06](#s06-depth-and-posture) from W02 and [S19A](#s19a-retagged-deployment) from [#19](https://github.com/DenisSergeevitch/whales2human/pull/19). Match [S58B](#s58b-spectral-labels) labels and timing types to pressure, pitch and starts on eight dates. |
| 2026-12-20 | @vezmenov · [#62](https://github.com/DenisSergeevitch/whales2human/pull/62) | [T02](theories/current/paired-opening.md) | Use [S01](#s01-dominica-dialogues) development and [S04](#s04-may-recordings) launch sheets from W03 plus [S19A](#s19a-retagged-deployment) from [#19](https://github.com/DenisSergeevitch/whales2human/pull/19). Predict second clicks. Check anonymous starts in [S05](#s05-birth-encounter) from W01 and [S62R](#s62r-remote-codas), with a waveform check on S62R. |
| 2026-12-20 | @vezmenov · [#70](https://github.com/DenisSergeevitch/whales2human/pull/70) | [T02](theories/current/bottom-pressure.md) | Reuse [S09](#s09-whalesonic) from F01. Match pulses from ten bottom recordings by two delays. Forecast irregular gaps and check competing waveforms, timing and buoy controls. |

For a new entry use the date, owner, linked PR number, experiment ID, linked source IDs and exact use. Record new inputs, reuse and corrected credit explicitly. For a change that uses no research source, state what changed and write “No new data or external material.” A proposal distinguishes planned sources from those already used.

## S01 Dominica dialogues

**Pratyusha Sharma, Shane Gero, Roger Payne, David F. Gruber, Daniela Rus, Antonio Torralba and Jacob Andreas**, with Project CETI and the Dominica Sperm Whale Project. [Contextual and combinatorial structure in sperm whale vocalisations](https://doi.org/10.1038/s41467-024-47221-8), *Nature Communications* (2024). [Versioned repository](https://github.com/Project-CETI/sw-combinatoriality/tree/7228c8eed2cc27ddd23b74c51aeccec9d762389e).

- [sperm-whale-dialogues.csv](https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv) supplies timing, deployment and local role labels. SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`.
- [ornaments.p](https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/ornaments.p) supplies one binary label per dialogue row, same team and revision as S01. SHA-256 8e37ba3e6ee9938286cc255be0a5fd07067fd8aa4b0393c8978e9968c1655f1d. See [Sharma et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11076547/) for ornamentation. The replay checks the file hash and reads only the flat flag opcodes. The original labels and dialogue files stay with their authors. No separate data license was identified.
- [DominicaCodas.csv](https://github.com/Project-CETI/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv) supplies the older 2005–2012 subset in W04. SHA-256 `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`.
- The paper carries CC BY 4.0. We found no standalone license in this code repository at that revision. We link to its files and do not bundle them. The replay scripts use the seven development dates in [the methods](experiments/README.md#which-recordings-count). F04 preserves the original one-time score on six later dates.

## S02 Pacific codas

**Taylor A. Hersh, Shane Gero, Luke Rendell, Maurício Cantor, Lindy Weilgart and colleagues**, including the Pacific field and archive teams credited in [Evidence from sperm whale clans of symbolic marking in non-human cultures](https://doi.org/10.1073/pnas.2201692119), *PNAS* (2022). See the [complete author and contributor list](https://pmc.ncbi.nlm.nih.gov/articles/PMC9478646/).

[OSF project](https://osf.io/ae6pd/) · [Pacific table, version 2](https://osf.io/download/9hwmj/?version=2) · [Data dictionary and correction](https://osf.io/download/2jhd4/). We use the intervals for all eligible rows in `pacific_coda_data.csv`, including longer sequences outside the paper's main classification. SHA-256 `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`. The archive's November 2022 correction concerns duration. We sum the intervals ourselves. No separate dataset license was apparent in the project metadata. Retrieve from OSF.

## S03 Galapagos codas

**Gašper Beguš**, depositor of [Spectral properties of sperm whale coda vowels off Galápagos Islands, Ecuador](https://osf.io/xbaur/) (2026). [CSV](https://osf.io/download/tgn2u/) named `codasp.galapagos.20260423.csv`. We use dates and intervals only, independently of the vowel categories. SHA-256 `7836c5e6c051927f2f4ead31414ad3250603664ceaadcb43edde3c5aa34c638d`. No separate dataset license was apparent in the project metadata. Retrieve from OSF. The archive is separate from S02, which itself contains some Galápagos recordings.

## S04 May recordings

**Guy Gubnitsky, Yaly Mevorach, Shane Gero, David F. Gruber and Roee Diamant**. [Automatic detection and annotation of eastern Caribbean sperm whale codas](https://doi.org/10.1038/s41598-025-97009-z), *Scientific Reports* (2025). [Annotation worksheets](https://drive.google.com/drive/folders/18QCPA8cVxPD4j2qKmZoVAfSkJGHuSi5K) and [audio](https://drive.google.com/drive/folders/1Q6jTnLI9OhtLmjRDMKodFG4sNUi2bCUE).

May 20 and 23, 2018. [Input inventory](experiments/README.md#other-recordings) identifies the first worksheet of each selected file. W03 uses an acoustic reassessment of `sw140b_Coda_27`. We preserve the distinction between the recording and its original labels. Use the source terms for the public folders. No audio or spreadsheets are included here.

## S05 Birth encounter

**Yaniv Aluma, Zethra Baron, Ricardo Barrett, Courtney Baumgartner, Gašper Beguš and colleagues**, Project CETI, the Dominica Sperm Whale Project and the University of Haifa annotation team. [Description of a collaborative sperm whale birth and shifts in coda vocal styles during key events](https://doi.org/10.1038/s41598-025-27438-3), *Scientific Reports*. [Full credits and supplements](https://pmc.ncbi.nlm.nih.gov/articles/PMC13022504/).

The [Haifa annotation CSV](https://drive.google.com/file/d/15y5Yt0IKtH9wzFNWkyzNdDUnhp-a62Kn/view) corresponds to the first supplementary workbook. The 17 segments represent one encounter on 8 July 2023. SHA-256 `a5be2fc8c5f35efd3b5f815de7c9fcd4791e1e1e1e7eda8c116e399372f1e5b7`. The paper has a CC BY-NC-ND 4.0 notice. We link to the source files and report aggregate calculations.

## S06 Depth and posture

**Ellen Jacobs, Shane Gero, Chloe Malinka, Pernille Tønnesen, Kristian Beedholm, Stacy DeRuiter and Peter Teglberg Madsen**. [The active space of sperm whale codas](https://doi.org/10.1242/jeb.246442), *Journal of Experimental Biology* (2024). [Mendeley Data, version 2](https://doi.org/10.17632/msvscjgtfp.2), 6 February 2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

We aligned 10 Hz pressure and orientation measurements with S01. We filtered depth, estimated earlier descent speed and coded future shallow visits. [Dive decisions](experiments/dive-events.csv) are our derived classifications. No original sensor traces are included. The [replay instructions](experiments/README.md#dive-forecasts) identify the files and processing.

[T-37](theories/current/entry-motion.md) uses tag-frame acceleration A, pitch and pressure for the seven selected S01 wearers and adds `sw16_103aprh10.mat` from the same v2 archive, SHA-256 `5a6a8e10032a2e332dacbd10a29df5ffca0023308f6287500fb1381a1717171d`. We computed short-window movement summaries, aligned by file seconds, without redistributing measurements.

The [W03 array test](theories/failed/vertical-order.md) uses the same team's separate vertical array in the v2 release, all 30 deployment 1 multichannel WAV files from 13 April 2018. [Input names and SHA-256](experiments/vertical.sha256). The published methods describe five hydrophones spaced at 20 m and use 1,536 m/s for propagation calculations. We use this as a nominal benchmark. Filtering, pulse matching, timing bounds and exclusions are ours. No source audio included.

[T-58](theories/current/spectral-entry.md) uses pressure and pitch at 10 Hz for seven W02 development tags and `sw16_103aprh10.mat` from the same v2 archive, SHA-256 `5a6a8e10032a2e332dacbd10a29df5ffca0023308f6287500fb1381a1717171d`. We computed levels and two-second changes, aligned by file time.

## S07 WhAM clips

**Orr Paradise, Pranav Muralikrishnan, Liangyuan Chen, Hugo Flores García, Bryan Pardo, Roee Diamant, David F. Gruber, Shane Gero and Shafi Goldwasser**. [WhAM](https://arxiv.org/abs/2512.02206), NeurIPS 2025. Audio collected by the [Dominica Sperm Whale Project](https://www.thespermwhaleproject.org/). [DSWP dataset](https://huggingface.co/datasets/orrp/DSWP), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). W04 uses our reassignment of a quieter, overlapping series in stereo clip `1301.wav`. No sound is redistributed.

## S08 Hawaiian array

**NOAA Pacific Islands Fisheries Science Center**. [Hawaiian Islands Cetacean and Ecosystem Assessment Survey 2017, towed array data](https://doi.org/10.25921/e12p-gj65), edited and annotated for the 2022 DCLDE workshop in Oʻahu. [Dataset, citation and detection records](https://www.soest.hawaii.edu/ore/dclde/dataset/). F01 uses six-channel recordings from field encounters 121, 196, 264 and 266. [Sample times](theories/failed/rapid-invitation.md#hawaii). Follow the archive's attribution and reuse guidance. We report counts only.

[T02](theories/current/pacific-arrival.md) uses the [survey workbook](https://storage.googleapis.com/noaa-pifsc-bioacoustic/metadata/DCLDE2020%20DetectionData.xlsx) and six-channel audio on nine other dates. [Detection and sighting identifiers, dates and workbook hash](experiments/pacific-arrival-plan.md) · [Original FLAC names and SHA-256](experiments/pacific-arrival.sha256). We filtered samples, matched waveforms by relative arrival and compared predicted gaps. These assignments and timing summaries are ours. Link to the archive for the recordings and metadata.

## S09 WhaleSonic

**Jörg Rychen, Arvid Berg, Jerome Cohen, Isabel Driscoll, Alexander Eckerle, Valeria Falletta, Olga Filatova, Lena Gies, Pascale Hatt, Adrian Hiss, Franziska Krimmer, Corinna Lorenz, Joseph Mine, Charlotte Mommsen, Florian Schmidt, Rik Ubaghs, Kaja Wierucka and Richard Hahnloser**. [WhaleSonic, hydrophone array recordings of cetaceans in northern Norway, 2023–2024](https://doi.org/10.3929/ethz-b-000722140), ETH Zurich (2026), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). F01 compares relative arrivals measured from the 2 January 2024 18:18:30 UTC excerpt. The time differences and interpretation are ours.

For [T02](theories/current/array-pace.md) we used the archive’s recording overview and the first minute on 15 December 2023, first three minutes on December 1, 7 and 24, January 1 and 11 (2024). [Sample hashes](experiments/array-pace.sha256) identify the exact recording names, buoys and slices. Rec-B and Rec-D except Rec-A replaces D on December 1. We filtered the pressure samples, estimated relative delays and scored local paths. All assignments are ours. No audio, coordinates or third-party code included. The dated F01 example is separate. Its other Norway windows are unspecified.

[T02](theories/current/bottom-pressure.md) uses [ten bottom FLAC files](experiments/bottom-pressure.sha256) from nine dates and the simultaneous 19 December 2023 buoy file `2023-12-19--21-55-13--01-42-19.hdf5` (SHA-256 `7b5d85bd830bd8f319fc897bfac1aa5ef3e458f15f73628a507adff4d34ce254`). [Buoy slices and channel layout hashes](experiments/bottom_buoys.py). We selected the original periods with `Recordings/recording_overview.xlsx` (SHA-256 `813576277097ad2489b29be07b93de081e599902fb86f7b4f4fd67e232e7726d`) and used archive timing documentation. The [plan](experiments/bottom-pressure-plan.md) lists excerpt times. Filtered peaks, path assignments, levels relative to recent history, timing and forecast comparisons are our calculations. No coordinates or recordings included.

## S10 Crow study

**Maddie Cusimano, Benjamin Hoffman, Carlos Guzón-García and colleagues**. [Repertoire-behavior mapping reveals signal functions in cooperatively breeding crows](https://sciety.org/articles/activity/10.64898/2026.04.02.715916), [preprint](https://doi.org/10.64898/2026.04.02.715916) (2026). The inspiration for F01 was pairing a vocal signal with an independently measured action. We designed the whale-specific rhythm test. No crow data, figures or code were used.

## S11 Cover

The maintainer supplied the original 2688 × 1376 illustration. We used OpenAI image generation to redraw the lettering and instrument display for clarity. The [updated cover](assets/sperm-whale-coda-2x.webp) is a lossless 1752 × 897 WebP displayed at up to 876 pixels wide. Its traces and labels are illustrative and play no role in the analysis.

## S12 Autoresearch

Udit Goenka, [Autoresearch v2.2.2](https://github.com/uditgoenka/autoresearch/tree/050e30dc4ba0974b03f2873111b9901ec3211390/.agents/skills/autoresearch) (2026), [MIT license and copyright notice](.agents/skills/autoresearch/LICENSE). The [bundled skill](.agents/skills/autoresearch/SKILL.md) adapts the [Classic loop](https://github.com/uditgoenka/autoresearch/blob/050e30dc4ba0974b03f2873111b9901ec3211390/.agents/skills/autoresearch/autoresearch.md) for whale communication research. It derives the study design from the repository, records failed predictions, checks independent encounters and prepares a single contribution. Only the research workflow is included. This is a method credit.

## S19A Retagged deployment

**Maor Assayag, Shane Gero, Orr Paradise and Roee Diamant**. [Exploring statistical relations between coda sequences of Dominica sperm whale pairs](https://doi.org/10.1080/09524622.2026.2684665), *Bioacoustics* (2026). Field recordings by the Dominica Sperm Whale Project. We use the authors’ [retagged table](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv), SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`. Only sw103a, 12 April 2016, using their focal assignment, REC, start times and click intervals. We reconstruct click times and discard pairing and derived history fields. Other tags overlap earlier material. The [repository license](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/LICENSE) is Apache 2.0. No separate dataset license identified. Link only.

T-58 uses focal assignment, local roles, REC, start times and click intervals for 106a, 114b, 119b, 061b, 078a, 085a, 090a and sw103a, plus simultaneous tags only to flag duplicate credits.

## S58B Spectral labels

**Gašper Beguš, Maksymilian Dąbkowski, Ronald L. Sprouse, David F. Gruber and Shane Gero**. [The phonology of sperm whale coda vowels](https://doi.org/10.1098/rspb.2025.2994), *Proceedings of the Royal Society B* (2026). Recordings by the Dominica Sperm Whale Project. [OSF deposit](https://osf.io/9t6qu/) and [field definitions at the pinned Project CETI revision](https://github.com/Project-CETI/coda-vowel-phonology/blob/be751b8761c87813754dba10ad7068a9e71367c0/README.9t6qu.md). [T-58](theories/current/spectral-entry.md) joins the eight S19A tags by coda number, checking wearer status and duration. We take timing type and human category from `codamd.csv` and automated category from `codasp.csv`. [SHA-256 and analysis](experiments/spectral_entry.py). No standalone dataset terms identified in the pinned repository or its metadata. Link only, no source tables redistributed.

## S62R Remote codas

**Project CETI, Dominica Sperm Whale Project and the University of Haifa annotation team**. [SpermWhales collection](https://drive.google.com/drive/folders/1HkGZcpYbrft3pGtqdt45bUZXVcrJVrdm), Remote, CETI22 and CETI23. Shared through Guy Gubnitsky and Roee Diamant, [Detecting the presence of sperm whales’ echolocation clicks in noisy environments](https://arxiv.org/abs/2401.00900) (2024). See also Guy Gubnitsky, Yaly Mevorach, Shane Gero, David F. Gruber and Roee Diamant, [Automatic detection and annotation of eastern Caribbean sperm whale codas](https://doi.org/10.1038/s41598-025-97009-z) (2025). Mudit Sinha and Sanika Chavan's [Rhythm of the Deep](https://arxiv.org/abs/2606.16084) (2026) helped locate the 33 remote files.

[T02](theories/current/paired-opening.md) uses all 33 matching [WAVs](https://drive.google.com/drive/folders/1RIA6S_0DYRkJsUUiu6bs8XOVEV4TL_Ha) and [Haifa XLS sheets](https://drive.google.com/drive/folders/1NJU28rnhKiCd9mpvk9QwfXN3_TN_geH9) in the [input manifest](experiments/paired-opening.sha256). We ordered the first-sheet rows by time and checked channel-one pulse shapes around annotated openings. No persistent role inferred. No separate dataset license identified in these folders. Link only. Audio and annotation files remain with the source.

## Adding credit

Keep source IDs stable. Add the researchers or data stewards, title, year, persistent link, recording or table identifiers, revision or checksum, license or unresolved terms, and what you changed or measured. Link to the full author list when shortening it. Give separate credit for field collection, annotation, code and later reuse where appropriate. Log a correction in a new PR if attribution changes. The [project MIT license](LICENSE) applies to original project work and grants no new permission over third-party material.
