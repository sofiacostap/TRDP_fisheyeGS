#!/usr/bin/env bash
# Train Chairs with 24 views spanning one frozen 180-degree contiguous sector.
set -euo pipefail

root="/net/travail/sacosta/trdp-fisheyeGS"
run_id="chairs_contiguous180_pose24_cvo_recip_seed0_v1"
input="/local/sacosta/trdp-fisheyeGS/sparse_inputs/chairs_contiguous180_24_v1"
manifest="${root}/manifests/coverage/chairs_contiguous180_pose24_v1.json"
output="${root}/results/coverage/${run_id}"

test -d "$input"
test -f "$manifest"
test ! -e "$output"
mkdir -p "$(dirname "$output")"

CUDA_VISIBLE_DEVICES=0 "${root}/env/dfgs/bin/python" \
  "${root}/repo/DirectFisheye-GS-sparse/train_eval.py" \
  -s "$input" \
  -m "$output" \
  --eval \
  --split_manifest "$manifest" \
  --bs 2 \
  --cvo_preset recip \
  --iterations 30000 \
  --disable_viewer \
  --checkpoint_iterations 7000 14000 21000 28000 30000
