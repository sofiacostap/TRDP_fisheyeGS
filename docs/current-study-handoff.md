# Current Globe experiment handoff

## Scope

This is the active experiment plan. Work exclusively on the Globe scene until
the complete Globe analysis is reviewed. Do not extend the final selection
study to Chairs or Flowers yet.

The study contains 29 conditions: one completed full-view reference and 28
fixed-subset selection conditions. Verified conditions comprise the full-view reference, four Uniform PCA runs, four FPS runs, four Static COVER-inspired runs and twelve Random runs.

**25/29 Globe conditions artifact-verified** as of 2026-12-04. Four FVS conditions remain. See [December 4 verification](../results/globe-verification-2026-12-04.md) for all Random results and protocol evidence. The table below records the prior audit.

| Globe condition | PSNR (dB) | SSIM | LPIPS |
|---|---:|---:|---:|
| 3D angular FPS, 96 views | 23.2387 | 0.7750 | 0.2630 |
| Static COVER-inspired, 48 views | 22.6277 | 0.7503 | 0.2711 |

Seed provenance is indirect. The historical launcher at commit `7297d78` used the same variable for the `_seed0_v1` run name and the trainer's `--seed` argument. Neither log includes the exact invocation, and neither saved `cfg_args` records the seed.

## Main research question

How do training-view availability and selection strategies influence native
fisheye Gaussian Splatting reconstruction, and to what extent do selection
principles developed for perspective imaging remain effective?

## Research questions

### RQ1 Sensitivity to view scarcity

How does reducing the number of training views affect native-fisheye
reconstruction quality?

Compare the completed full-view reference with Uniform PCA selection at 12,
24, 48, and 96 training views.

### RQ2 Effect of spatial distribution

At a fixed training-view budget, does deliberately increasing spatial diversity
improve reconstruction compared with Random Selection?

The primary fixed-budget comparison is 24 views: Random versus Uniform PCA
versus 3D angular FPS. The same methods are also run at 12, 48, and 96 views
to show whether the spatial-distribution effect changes with scarcity.

### RQ3 Transferability of scene-aware selection

Do scene-aware view-selection principles developed for perspective imaging
improve native-fisheye reconstruction, and are their benefits consistent with
those reported for perspective cameras?

Compare FVS and static COVER-inspired selection with Random Selection; use
Uniform PCA and 3D angular FPS as spatial-only references. For FVS, compare its
effect over Random with NeRF Director's perspective-camera evidence. For the
static selector, compare the transfer of COVER's coverage principle, not a
numerical reproduction of published active COVER.

## Globe experiment matrix

| Selection method | 12 | 24 | 48 | 96 | Runs |
|---|---:|---:|---:|---:|---:|
| Uniform PCA | complete | complete | complete | complete | 4 |
| Random, selector seed 0 | verified | verified | verified | verified | 4 |
| Random, selector seed 1 | verified | verified | verified | verified | 4 |
| Random, selector seed 2 | verified | verified | verified | verified | 4 |
| 3D angular FPS | verified | verified | verified | verified | 4 |
| FVS | pending | pending | pending | pending | 4 |
| Static COVER-inspired | verified | verified | verified | verified | 4 |
| **Fixed-subset total** | **7** | **7** | **7** | **7** | **28** |

The completed full-view reference uses 189 training images, giving 29 total
conditions in the Globe study.

## Controlled configuration

| Parameter | Setting |
|---|---|
| Scene | Globe only |
| Candidate training images | 189 |
| Held-out test images | 27 |
| Reconstruction backbone | DirectFisheye-GS with native fisheye inputs |
| COLMAP reconstruction | Same frozen full-scene reconstruction |
| Iterations | 30,000 |
| Batch size | 2 |
| CVO | Reciprocal preset |
| Training seed | Fixed at 0 for the primary matrix |
| Evaluation | PSNR, SSIM, LPIPS on every held-out test camera |

The only primary experimental variables are training-view count and selected
training-image manifest. The three Random selector seeds vary image selection,
not model initialization.

## Analysis

For each budget, compute the mean and standard deviation over the three Random
runs. Report the absolute difference relative to mean Random for Uniform PCA,
3D angular FPS, FVS, and static COVER-inspired selection.

- Use dB differences for PSNR.
- Use signed absolute differences for SSIM and LPIPS.
- Do not pool raw PSNR across Globe and perspective-camera papers.
- Report perspective-paper method-versus-Random results beside the Globe
  effect, with dataset, camera model, budget, backbone, and test protocol.

Main deliverables are metrics versus view count, improvement-over-Random plots
with Random error bars, selected-view layouts, matched held-out renders, and
spatial error maps.

## Execution order

1. Review and preflight FVS and freeze four Globe manifests.
2. Analyse the complete Globe matrix before considering other scenes.

## Repository status

Already available in this repository are the shared CREMI environment notes,
frozen Globe test-split context, prior Uniform PCA results, and earlier pilot
materials. `scripts/create_random_selection_manifest.py` creates the 12
Random manifests from a same-budget frozen template; the selector seed changes
only the image subset. `scripts/run_selection_study.sh` accepts `random` and
keeps the model training seed independent. FVS support is intentionally not
implemented until its pipeline is supplied and reviewed.

Older PCA-first handoff documents are retained as historical project context.
This file is the source of truth for the active work.

## Key references

- Xiao et al. 2024. NeRF Director: Revisiting View Selection in Neural Volume
  Rendering. CVPR. https://openaccess.thecvf.com/content/CVPR2024/papers/Xiao_NeRF_Director_Revisiting_View_Selection_in_Neural_Volume_Rendering_CVPR_2024_paper.pdf
- Chen et al. 2026. Coverage Optimization for Camera View Selection. CVPR.
  https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_Coverage_Optimization_for_Camera_View_Selection_CVPR_2026_paper.pdf
- Yang et al. 2026. DirectFisheye-GS: Enabling Native Fisheye Input in Gaussian
  Splatting with Cross-View Joint Optimization. CVPR.
  https://openaccess.thecvf.com/content/CVPR2026/html/Yang_DirectFisheye-GS_Enabling_Native_Fisheye_Input_in_Gaussian_Splatting_with_Cross-View_CVPR_2026_paper.html
