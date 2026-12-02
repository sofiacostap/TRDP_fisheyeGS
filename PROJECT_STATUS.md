# TRDP Final — Project Status

## Current state

The project has a reproducible shared CREMI environment, frozen data splits,
full-view baselines, a completed uniform-sparsity calibration, and an active
Globe-first selection-study matrix. The current repository branch is `main`.

### Verified full-view baselines

| Scene | Train/test | PSNR | SSIM | LPIPS | Output |
|---|---|---:|---:|---:|---|
| Chairs | all eligible / 28 tests | 25.6681 | 0.8834 | 0.2049 | `/net/travail/sacosta/trdp-fisheyeGS/results/baselines/chairs_cvo_recip_30000_v1` |
| Globe | 189 eligible / 27 tests | 24.3214 | 0.8012 | 0.2483 | `/net/travail/sacosta/trdp-fisheyeGS/results/baselines/globe_cvo_recip_30000_v3` |

### Verified uniform-PCA sparsity calibration

| Scene | Views | PSNR | SSIM | LPIPS |
|---|---:|---:|---:|---:|
| Chairs | 12 / 24 / 48 / 96 | 19.5072 / 20.0334 / 22.4447 / 24.6223 | .7298 / .7649 / .8276 / .8688 | .3174 / .2823 / .2328 / .2110 |
| Globe | 12 / 24 / 48 / 96 | 18.2582 / 20.1751 / 22.1003 / 23.3265 | .5825 / .6672 / .7440 / .7774 | .3982 / .3276 / .2768 / .2614 |

**Confirmed finding:** quality improves with more uniformly distributed views
on these fixed splits. This calibrates scarcity; it does not establish that a
selection method is superior.

## Last execution audit (2026-12-02)

- Globe FPS 12/24 and Static COVER-inspired 12/24 were verified as compatible
  with the frozen test split and can be reused.
- Globe Static COVER-inspired 48 and Globe FPS 96 were actively training on
  `xeonphi` when last checked. Their final results were **not verified**.
- A Globe FPS 48 launch on `albans` exited before training. Its empty output,
  configuration stub, and zero-byte log were removed. It remains pending.
- Twelve validated Globe Random manifests exist in shared storage; their
  training runs are pending.
- FVS runs are intentionally pending.

## Key paths and scripts

| Purpose | Location |
|---|---|
| Active protocol | `docs/current-study-handoff.md` |
| Final-project compact handoff | `PROJECT_CONTEXT.md`, `EXPERIMENT_PLAN.md`, this file |
| Full baselines and results | `results/baseline-summary.md`, `/net/travail/sacosta/trdp-fisheyeGS/results/baselines/` |
| Uniform pilot results | `results/sparse-view-count-summary.md` |
| Final-study outputs | `/net/travail/sacosta/trdp-fisheyeGS/results/selection-study/` |
| Final-study manifests | `/net/travail/sacosta/trdp-fisheyeGS/manifests/selection-study/globe/` |
| Random generator | `scripts/create_random_selection_manifest.py` |
| Generic launcher | `scripts/run_selection_study.sh` |
| Environment record | `environments/jessica/` |
| Flowers reference code | `external/flowers-reference` submodule |

Recent relevant commits on `main`: `9bc93cf` (execution status), `b7763a3`
(Random helper fix), `a9b3c71` (independent seeds), `7297d78` (Random support),
`9f7f071` (Globe-first matrix).

## Known technical constraints

- `/net/travail` storage is quota-limited. Selection-study outputs were about
  9.5 GB at the last audit; completed runs commonly occupy roughly 0.7–1.1 GB.
  Check quota and output size before queueing many runs.
- GPU host availability is unstable. `xeonphi` was healthy; `albans` failed
  this training launch; other hosts may be unreachable or busy.
- Do not treat a created output directory or an initial `cfg_args` file as a
  successful run. Confirm a live training process/log, then final metrics.
- The full-scene COLMAP geometry includes test-assisted reconstruction. This
  is an explicit limitation, not an end-to-end sparse-COLMAP result.

## Immediate next steps

1. Recheck the two last-started xeonphi runs; validate final outputs if done.
2. Run/re-run FPS 48 and Static COVER-inspired 96 on a healthy compatible GPU.
3. Run the twelve Random manifests, respecting quota; compute mean/std by
   selector seed at each budget.
4. Integrate and preflight the FVS pipeline; freeze FVS manifests before GPU
   use.
5. Analyse the complete Globe matrix before deciding on Chairs/Flowers final
   extensions.

## Responsibilities

| Owner | Current responsibility |
|---|---|
| Sofia | Protocol ownership, shared CREMI/GitHub workspace, manifests, run audit, results analysis, reporting integration |
| Partner | Deliver and explain FVS pipeline; contribute literature/method evidence and validate method-specific assumptions |
| Both | Agree final method definitions, review reproducibility records, interpret results and limitations |

The exact owner of any additional selector implementation is not yet formally
recorded; assign it before starting that method.
