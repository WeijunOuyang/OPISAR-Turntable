# -*- coding: utf-8 -*-
"""Sanity checks for the OPISAR-Turntable v1 dataset layout.

Usage: python verify_dataset.py <processed_dir> [--check-images]
"""
import json
import os
import sys
from collections import Counter

import numpy as np
import pandas as pd


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "processed"
    idx = pd.read_csv(os.path.join(root, "index.csv"))
    st = json.load(open(os.path.join(root, "prep_stats.json"), encoding="utf-8"))
    sp = json.load(open(os.path.join(root, "splits.json"), encoding="utf-8"))

    print("frames:", len(idx))
    print("targets:", len(idx["target"].unique()))
    print("pitch:", sorted(idx["el"].unique().tolist()))
    print("azimuths:", len(idx["az"].unique()))
    per_view = idx.groupby(["target", "az", "el"]).size()
    print("frames per view:", sorted(per_view.unique().tolist()))
    per_target = idx.groupby("target").size()
    print("frames per target:", sorted(per_target.unique().tolist()))

    assert len(idx) == 29 * 7 * 12 * 5
    assert len(idx["target"].unique()) == 29
    assert sorted(idx["el"].unique().tolist()) == [50, 60, 65, 70, 75, 80, 85]
    assert set(idx["az"].unique()) == set(range(0, 360, 30))
    assert set(per_view.unique()) == {5}
    assert set(per_target.unique()) == {420}
    assert len(st) == 29 * 7 * 12

    for name, folds in sp.items():
        if not isinstance(folds, list):
            continue
        for fi, fold in enumerate(folds):
            if not isinstance(fold, dict) or "train" not in fold:
                continue
            tr, va, te = (set(fold.get(k, [])) for k in ("train", "val", "test"))
            assert not (tr & te) and not (tr & va) and not (va & te), (name, fi, "overlap")
            print("%s fold%d: train %d / val %d / test %d" % (name, fi + 1, len(tr), len(va), len(te)))

    if "--check-images" in sys.argv:
        img = np.load(os.path.join(root, "images_f16.npy"), mmap_mode="r")
        print("images:", img.shape, img.dtype, "%.2f GB" % (img.nbytes / 2 ** 30))
        assert img.shape == (len(idx), 512, 256, 3)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
