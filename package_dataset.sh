#!/bin/bash
# Package OPISAR-Turntable v1 for archival (run inside the processed/ parent dir).
# Produces: opisar-v1-meta.tar.gz (index/splits/stats/README), split image volumes, sha256 manifest.
set -e
SRC=${1:-processed}
OUT=${2:-release}
mkdir -p "$OUT"

tar czf "$OUT/opisar-v1-meta.tar.gz" \
    "$SRC/index.csv" "$SRC/prep_stats.json" "$SRC/splits.json" README.md verify_dataset.py

# split the 8.92 GB image array into 1.9 GB volumes (GitHub-release friendly)
split -b 1900M -d "$SRC/images_f16.npy" "$OUT/images_f16.npy.part"

sha256sum "$OUT"/* > "$OUT/SHA256SUMS"
echo "packaged into $OUT:"
ls -lh "$OUT"
echo "Reassemble: cat \$OUT/images_f16.npy.part* > images_f16.npy && sha256sum -c SHA256SUMS"
