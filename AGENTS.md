# Instructions for coding agents

## Start here

Read, in order:

1. `PROJECT_CONTEXT.md`
2. `EXPERIMENT_PLAN.md`
3. `PROJECT_STATUS.md`
4. `DECISION_LOG.md`
5. `docs/current-study-handoff.md` for the live detailed Globe status

These files supersede historical pilot briefs unless a task explicitly says
otherwise. Do not create reports, slides, or new experiments unless requested.

## Reproducibility rules

- The active scope is **Globe only** until its full matrix is reviewed.
- Never change a frozen manifest, test split, COLMAP provenance, or controlled
  training setting for an existing condition.
- Primary settings: DirectFisheye-GS native fisheye; reciprocal CVO; 30,000
  iterations; batch size 2; training seed 0; repository default resolution;
  same held-out test images.
- Random selector seeds 0/1/2 change only the subset. Do not pass a selector
  seed as the model training seed.
- Do not claim Static COVER-inspired is a reproduction of active COVER.
- Do not launch FVS until its pipeline has been supplied, inspected, preflighted
  and its manifests frozen.

## Before running a GPU job

1. Confirm host reachability, compatible CUDA GPU, and no conflicting process.
2. Check personal quota and existing output sizes.
3. Confirm the exact output directory does not exist.
4. Validate that selected train images and test images do not overlap.
5. Record command, host, GPU, manifest path, Git commit, and start time.

Use the shared environment and paths:

```bash
source /net/travail/sacosta/trdp-fisheyeGS/metadata/setup/jessica_activate.sh
cd /net/cremi/sacosta/TRDP_fisheyeGS-control
git pull --ff-only origin main
bash scripts/run_selection_study.sh globe <selector> <12|24|48|96> <gpu> 0 [selector-seed]
```

For Random, the final argument is mandatory in practice, for example:

```bash
bash scripts/run_selection_study.sh globe random 24 0 0 1
```

## After running

- Verify a live Python training process and a non-empty progressing log; a
  directory or `cfg_args` alone is a failed/incomplete launch.
- On completion, validate final aggregate metrics, per-view test metrics,
  renders, final point cloud/checkpoint, manifest identity, and no train/test
  overlap.
- Record outcome in `PROJECT_STATUS.md`/the live handoff and commit only small
  source, manifest, metric-summary, or documentation changes.
- Do **not** commit raw images, checkpoints, dense renders, point clouds, logs,
  archives, secrets, or virtual environments.
- Delete only empty/partial artifacts created by the failed job after verifying
  their exact path and contents.

## Code/configuration changes

- Use `apply_patch` for repository edits.
- Make the smallest change that preserves the controlled protocol.
- Keep a selector’s inputs, tie-breaking, seed, and output manifest explicit.
- Do not overwrite or silently reuse a run ID. Each output must identify scene,
  selector, budget, training seed, and (for Random) selector seed.
- Test Python syntax and shell syntax before committing. Do not rely on a
  successful `tmux` session creation as proof of training.

## Documentation routing

- Scientific definition or terminology: `PROJECT_CONTEXT.md`.
- Matrix, metrics, and run eligibility: `EXPERIMENT_PLAN.md`.
- What is known, running, failed, or next: `PROJECT_STATUS.md`.
- Why a choice exists or changed: `DECISION_LOG.md`.
- Environment installation/activation: `environments/jessica/README.md`.
- Flowers private geometry/reference integration: `docs/flowers-reference-integration.md`.
