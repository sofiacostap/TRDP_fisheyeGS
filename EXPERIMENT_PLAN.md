# TRDP Final — Experiment Plan

## Governing protocol

The active final study is **Globe only**. Use one frozen full-scene COLMAP
reconstruction, one permanent held-out 27-image test set, and the same 189
eligible training candidates for every Globe condition. Do not alter a frozen
manifest after a run starts.

| Controlled variable | Fixed setting |
|---|---|
| Model | DirectFisheye-GS, native fisheye input |
| CVO | reciprocal preset |
| Iterations | 30,000 |
| Batch size | 2 |
| Training seed | 0 |
| Evaluation | `--eval`, all 27 held-out test cameras |
| Resolution | repository default working-resolution behaviour |
| Geometry | same frozen full-scene COLMAP reconstruction |
| Train/test separation | no selected train image may be a test image |

## Final Globe matrix

One full-view reference plus 28 fixed-subset conditions = **29 total runs**.

| Method | 12 | 24 | 48 | 96 | Runs | RQ |
|---|---:|---:|---:|---:|---:|---|
| Full-view reference (189 train images) | — | — | — | — | 1 | reference |
| Uniform PCA-angle | 1 | 1 | 1 | 1 | 4 | RQ1, RQ2 reference |
| Random, selector seed 0 | 1 | 1 | 1 | 1 | 4 | RQ1–RQ3 baseline |
| Random, selector seed 1 | 1 | 1 | 1 | 1 | 4 | RQ1–RQ3 baseline |
| Random, selector seed 2 | 1 | 1 | 1 | 1 | 4 | RQ1–RQ3 baseline |
| 3D angular FPS | 1 | 1 | 1 | 1 | 4 | RQ2; RQ3 reference |
| FVS / NeRF Director | 1 | 1 | 1 | 1 | 4 | RQ3 |
| Static COVER-inspired | 1 | 1 | 1 | 1 | 4 | RQ3 |

### Method definitions

1. **Uniform PCA-angle:** projected camera centres on PCA axes 1–2; select
   views closest to equally spaced azimuth targets.
2. **Random:** three samples without replacement per budget, selector seeds
   0/1/2. The training seed stays 0.
3. **3D angular FPS:** deterministic farthest-point sampling of camera
   directions to promote wide directional spacing.
4. **FVS:** NeRF Director fixed-subset method using camera and shared
   COLMAP-track information. Do not launch until implementation is supplied,
   reviewed, and produces frozen manifests.
5. **Static COVER-inspired:** pre-training static score based on frozen
   COLMAP scene-point observation/visibility and viewing-direction coverage.
   It is not published sequential active COVER.

## Completion ledger (last verified 2026-12-04)

**25/29 Globe conditions artifact-verified** as of 2026-12-04. Four FVS conditions remain. See [December 4 verification](results/globe-verification-2026-12-04.md) for all Random results and protocol evidence. The table below records the prior audit.

| Globe condition | PSNR (dB) | SSIM | LPIPS |
|---|---:|---:|---:|
| 3D angular FPS, 96 views | 23.2387 | 0.7750 | 0.2630 |
| Static COVER-inspired, 48 views | 22.6277 | 0.7503 | 0.2711 |

Seed provenance is indirect. The historical launcher at commit `7297d78` used the same variable for the `_seed0_v1` run name and the trainer's `--seed` argument. Neither log includes the exact invocation, and neither saved `cfg_args` records the seed.

| Condition family | 12 | 24 | 48 | 96 | Status |
|---|---|---|---|---|---|
| Full-view reference | - | - | - | - | complete |
| Uniform PCA-angle | complete | complete | complete | complete | verified metrics available |
| Random (all seeds) | verified | verified | verified | verified | three seeds per budget |
| 3D angular FPS | verified | verified | verified | verified | all budgets verified |
| Static COVER-inspired | verified | verified | verified | verified | all budgets verified |
| FVS | pending | pending | pending | pending | blocked on pipeline review |

“Started” is not “complete”: do not report a metric until final output,
metrics, renders, and manifest consistency have been checked.

## Evaluation and analysis

For every completed run, retain: manifest and selector parameters, aggregate
and per-test-view PSNR/SSIM/LPIPS, test renders and RGB targets, training log,
elapsed time, final checkpoint/point cloud subject to storage policy.

- **Primary metric:** aggregate mean across all held-out test cameras.
- **PSNR/SSIM/LPIPS:** higher PSNR/SSIM is better; lower LPIPS is better.
- **Random summary:** mean and standard deviation over selector seeds 0/1/2.
- **Method effect:** method metric minus matched Random mean at same scene and
  budget (dB difference for PSNR; signed absolute differences for SSIM/LPIPS).
- **Diagnostics:** per-test-view distributions, selected-camera layouts,
  matched renders, and spatial RGB-error maps. These explain a result but do
  not replace aggregate evaluation.

Do not pool raw PSNR from Globe with perspective papers. Compare the
direction/magnitude of within-study **method-over-Random** effects and state
different datasets, cameras, backbones, budgets, and test protocols.

## Earlier pilots: retained but not the final matrix

Chairs and Globe uniform-count pilots (12/24/48/96) are completed. Fixed
24-view contiguous 90°/180° camera-path coverage pilots are historical
explorations, not part of the final selection matrix. They may inform
discussion, but must not be presented as equivalent to the Static
COVER-inspired selector.
