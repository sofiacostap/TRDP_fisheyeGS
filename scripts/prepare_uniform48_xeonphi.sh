#!/usr/bin/env bash
# Build 48-view manifests and host-local inputs from the validated 24-view layout.
set -euo pipefail

root="/net/travail/sacosta/trdp-fisheyeGS"
for scene in chairs globe; do
  target="/local/sacosta/trdp-fisheyeGS/sparse_inputs/${scene}_uniform48_v1"
  test ! -e "$target"

  "${root}/env/dfgs/bin/python" "${root}/scripts/create_uniform_pose_manifest.py" \
    --baseline-manifest "${root}/manifests/baselines/${scene}_fullview_split_v1.json" \
    --images-bin "${root}/data/reconstructions/${scene}/sparse/0/images.bin" \
    --output "${root}/manifests/sparse/${scene}_uniform_pose_48_v1.json" \
    --count 48

  cp -a "/local/sacosta/trdp-fisheyeGS/sparse_inputs/${scene}_uniform24_v1" "$target"
done
