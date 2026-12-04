#!/usr/bin/env bash
# Prepare the 96-view Chairs condition on Jessica from the validated 12-view input layout.
set -euo pipefail

root="/net/travail/sacosta/trdp-fisheyeGS"
target="/local/sacosta/trdp-fisheyeGS/sparse_inputs/chairs_uniform96_v1"
test ! -e "$target"

"${root}/env/dfgs/bin/python" "${root}/scripts/create_uniform_pose_manifest.py" \
  --baseline-manifest "${root}/manifests/baselines/chairs_fullview_split_v1.json" \
  --images-bin "${root}/data/reconstructions/chairs/sparse/0/images.bin" \
  --output "${root}/manifests/sparse/chairs_uniform_pose_96_v1.json" \
  --count 96

cp -a "/local/sacosta/trdp-fisheyeGS/sparse_inputs/chairs_uniform12_v1" "$target"
