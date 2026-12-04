#!/usr/bin/env bash
# Prepare Globe with 24 views over a frozen 180-degree contiguous sector.
set -euo pipefail

root="/net/travail/sacosta/trdp-fisheyeGS"
manifest="${root}/manifests/coverage/globe_contiguous180_pose24_v1.json"
target="/local/sacosta/trdp-fisheyeGS/sparse_inputs/globe_contiguous180_24_v1"

test ! -e "$manifest"
test ! -e "$target"
mkdir -p "${root}/manifests/coverage"
"${root}/env/dfgs/bin/python" "${root}/scripts/create_contiguous_coverage_manifest.py" \
  --baseline-manifest "${root}/manifests/baselines/globe_fullview_split_v1.json" \
  --images-bin "${root}/data/reconstructions/globe/sparse/0/images.bin" \
  --output "$manifest" --count 24 --coverage-degrees 180 --centre-degrees 0
mkdir -p "${target}/sparse/0"
ln -s "${root}/data/selected/globe/images" "${target}/images"
for file in cameras.bin images.bin points3D.bin project.ini; do
  ln -s "${root}/data/reconstructions/globe/sparse/0/${file}" "${target}/sparse/0/${file}"
done
