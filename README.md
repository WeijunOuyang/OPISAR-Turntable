# OPISAR-Turntable v1: A Seven-Pitch ISAR Benchmark for Space-Target Recognition

Simulated turntable ISAR dataset of 29 space targets over seven spin-axis pitch angles, with paired S- and C-band subsets. Generated with the OPISAR simulator (PO+PTD facet scattering, PFA imaging) at the National University of Defense Technology.

## 1. At a glance

| Item | Value |
|---|---|
| Targets | 29 classes (one 3-D facet model each) |
| Pitch angles (el) | 50/60/65/70/75/80/85 deg (7 levels) |
| Azimuth views (az) | 12 per target (0-330 deg, 30 deg step) |
| Frames per view | 5 (spin angles approx. 0/70.8/141.6/212.5/283.3 deg) |
| Image size | 512 (range) x 256 (cross-range), 3 channels [20log10|amp|, cos phi, sin phi], float16 |
| Total frames | 29 x 7 x 12 x 5 = 12 180 |
| File size | 8.92 GB (`images_f16.npy`) |
| Radar (Ku band) | fc = 16.6 GHz, B = 2.0 GHz, PRF 2.9-19.6 Hz, CPI 20-300 s (view-length dependent; BeiDou3 3.2 Hz / 300 s) |
| Resolution | range 0.075 m, cross-range approx. 0.088 m |
| Simulator | OPISAR-Turntable v1, PO+PTD, facet density 400, PFA, Kaiser window (256 samples, 80% overlap) |
| Target size | 1.6-22.7 m (per-class metadata in `prep_stats.json`) |

Paired band subsets (same targets, same azimuth grid, same frame index):

| Band | fc / B | Range res. | Frames | Notes |
|---|---|---|---|---|
| S | 3.2 GHz / 0.5 GHz | 0.30 m | 1740 (29 x 12 x 5, el=85) | frame angles 0/66/132/198/264 deg |
| C | 5.4 GHz / 1.0 GHz | 0.15 m | 1740 (29 x 12 x 5, el=85) | frame angles scaled by wavelength |

## 2. Directory layout

```
processed/
  images_f16.npy    # (12180, 512, 256, 3) float16, index order = index.csv
  index.csv         # target, az, el, frame, angle_deg, nan_frac
  prep_stats.json   # per-view simulation metadata (n_range, dx, dy, TgtSize, nan_frac)
  splits.json       # protocol definitions P-A ... P-M
processed_sband/    # S-band subset, same layout (1740 frames)
processed_cband/    # C-band subset, same layout (1740 frames) [built as data_band_5.4G_1000M]
raw/                # original per-view zips, one zip = one (az, el) view = 5 .mat frames
```

## Data access

This repository hosts the metadata (`index.csv`, `prep_stats.json`, `splits.json`), the protocol definitions, the verification script, a metadata release (tag `v1-meta`) and the image array as five split volumes in release `v1-images` (img.partaa--partae, 8.92 GB total; reassemble with `cat img.partaa img.partab img.partac img.partad img.partae > images_f16.npy`). The `package_dataset.sh` script regenerates the volumes and a `SHA256SUMS` manifest.

Verification and packaging: `python verify_dataset.py .` (structure checks, seconds) and `bash package_dataset.sh processed release` (1.9 GB split volumes + SHA256SUMS). Release assets: `index.csv`, `prep_stats.json`, `splits.json`, `targets_stats.csv` and the split `images_f16.npy` volumes.

Loading:

```python
import numpy as np, pandas as pd
img = np.load("processed/images_f16.npy", mmap_mode="r")   # (N, 512, 256, 3)
idx = pd.read_csv("processed/index.csv")
x = img[0].astype(np.float32)                              # range x cross-range x 3
```

## 3. Protocols

Protocol definitions P-A through P-M (pitch/azimuth hold-out, dose-response, multi-source, K-shot, dense-source, source-count scans) are given in the companion paper. `splits.json` stores the exact file lists per protocol.

## 4. Notes and known issues

- Target directory names in `raw/` retain legacy GBK encoding; `index.csv` target names are the authoritative ASCII identifiers.
- `ShZh_sub` is excluded (all-NaN views).
- The Ku-band main set is frequently referred to as "X-band" in internal logs before 2026-12-02; the physical parameters are fc = 16.6 GHz, B = 2 GHz (Ku band). Papers use "Ku band".

## 5. Citation

Companion paper (under review): "OPISAR-Turntable: A Seven-Pitch ISAR Benchmark and Source-Density Regularities for Space-Target Recognition".
