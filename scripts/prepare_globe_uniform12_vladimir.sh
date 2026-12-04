#!/usr/bin/env bash
# Prepare the 12-view Globe condition on Vladimir using shared canonical data.
set -euo pipefail

root="/net/travail/sacosta/trdp-fisheyeGS"
target="/local/sacosta/trdp-fisheyeGS/sparse_inputs/globe_uniform12_v1"
test ! -e "$target"

"${root}/env/dfgs/bin/python" "${root}/scripts/create_uniform_pose_manifest.py" \
  --baseline-manifest "${root}/manifests/baselines/globe_fullview_split_v1.json" \
  --images-bin "${root}/data/reconstructions/globe/sparse/0/images.bin" \
  --output "${root}/manifests/sparse/globe_uniform_pose_12_v1.json" \
  --count 12

mkdir -p "${target}/sparse/0"
ln -s "${root}/data/selected/globe/images" "${target}/images"
for file in cameras.bin images.bin points3D.bin project.ini; do
  ln -s "${root}/data/reconstructions/globe/sparse/0/${file}" "${target}/sparse/0/${file}"
done
