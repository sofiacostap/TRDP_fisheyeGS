#!/usr/bin/env bash
# Prepare the approved Chairs 24-view, 180-degree contiguous-coverage condition.
set -euo pipefail

root="/net/travail/sacosta/trdp-fisheyeGS"
manifest="${root}/manifests/coverage/chairs_contiguous180_pose24_v1.json"
target="/local/sacosta/trdp-fisheyeGS/sparse_inputs/chairs_contiguous180_24_v1"

test ! -e "$manifest"
test ! -e "$target"

mkdir -p "${root}/manifests/coverage"
"${root}/env/dfgs/bin/python" "${root}/scripts/create_contiguous_coverage_manifest.py" \
  --baseline-manifest "${root}/manifests/baselines/chairs_fullview_split_v1.json" \
  --images-bin "${root}/data/reconstructions/chairs/sparse/0/images.bin" \
  --output "$manifest" \
  --count 24 \
  --coverage-degrees 180 \
  --centre-degrees 0

mkdir -p "${target}/sparse/0"
ln -s "${root}/data/selected/chairs/images" "${target}/images"
for file in cameras.bin images.bin points3D.bin project.ini; do
  ln -s "${root}/data/reconstructions/chairs/sparse/0/${file}" "${target}/sparse/0/${file}"
done

echo "Prepared input: ${target}"
echo "Frozen manifest: ${manifest}"
