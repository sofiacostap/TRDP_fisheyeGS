# Current study handoff

## Purpose

This document is the current source of truth for the final TRDP experiment
phase. It supersedes earlier plans that made PCA-angle the primary baseline or
treated the static selector as published COVER.

The study asks whether view-selection principles with perspective-camera
evidence remain useful for native-fisheye DirectFisheye-GS.

## Final question

At matched training-view budgets, do 3D angular FPS, NeRF Director FVS, and a
static COVER-inspired selector improve held-out native-fisheye reconstruction
over Random Selection? Where a perspective-camera paper reports the same
method family against Random, is the direction and practical scale of the
fisheye effect consistent with that evidence?

## Methods

| Role | Method | Comparison | Literature link |
|---|---|---|---|
| Shared baseline | Random Selection | Three independently sampled manifests per scene and budget | Used by both NeRF Director and COVER |
| Spatial control | 3D angular FPS | FPS minus mean Random | Closest counterpart: spatial-only FVS ablation in NeRF Director |
| Published method | NeRF Director FVS | FVS minus mean Random | Direct fixed-subset method transfer |
| Project adaptation | Static COVER-inspired visibility-and-direction selector | Static selector minus mean Random | Coverage-principle transfer, not a direct COVER reproduction |

PCA-angle remains a completed preliminary control. Keep its results and
manifests in the repository, but do not make it the primary final comparison.

## What is fixed for every direct comparison

- scene: Flowers, Chairs, or Globe;
- training-view budget: 12, 24, 48, or 96;
- frozen full-scene COLMAP reconstruction and candidate-image ordering;
- permanent held-out test images and evaluation code;
- native fisheye inputs, DirectFisheye-GS, 30,000 iterations, batch size 2,
  reciprocal CVO preset, resolution behaviour, and training seed;
- output and metrics collection.

Only the selected training-image manifest changes.

## Primary matrix

For each scene and budget, run:

1. Random Selection manifest 0;
2. Random Selection manifest 1;
3. Random Selection manifest 2;
4. 3D angular FPS manifest;
5. NeRF Director FVS manifest;
6. static COVER-inspired selector manifest.

This is 3 scenes x 4 budgets x 6 manifests = 72 primary runs. The three
Random manifests measure selection variability. They are not training-seed
repeats. After the primary screen, repeat central claims with a new training
seed while preserving the selected-image manifests.

## Evaluation

For every run, render every frozen held-out test camera and compute mean PSNR,
SSIM, and LPIPS over the full test set. For a scene and budget, report:

- Random mean and standard deviation;
- FPS minus mean Random;
- FVS minus mean Random;
- static COVER-inspired selector minus mean Random;
- per-test-view metrics, matched renders, and error maps as diagnostics.

Use dB differences for PSNR and absolute signed differences for SSIM and LPIPS.
Do not average raw PSNR across papers or subtract perspective-paper PSNR from
fisheye PSNR.

## Perspective literature comparison

FVS has a direct perspective-camera Random baseline in NeRF Director. The
fisheye report should place its FVS-minus-Random effect next to the paper's
reported FVS-minus-Random effect, with camera model, dataset, budget, backbone,
and test protocol stated.

3D angular FPS is a spatial-only fisheye analogue of NeRF Director's
camera-distance-only farthest-view ablations. It is a closer literature link
than PCA-angle, but not an exact implementation of the published FVS metric.

The static selector is inspired by COVER's coverage principle. Published COVER
is an active sequential method, whereas this project selector chooses a full
fixed subset before training. The comparison therefore asks whether the
coverage principle remains useful after this static fisheye adaptation; it does
not claim to reproduce COVER numerically.

## Current repository state

Already present:

- full-view and sparse-view pilot results for Globe and Chairs;
- Flowers reference package and previous PCA, angular-FPS, and static-selector
  manifests/results;
- frozen scene/test-split documentation and CREMI environment instructions;
- the earlier report drafts and the current final-report outline.

Still to implement or freeze before GPU runs:

- reproducible Random manifest generator with selector seeds;
- FVS manifest generator following the frozen native-fisheye COLMAP tracks;
- final common launcher accepting `random`, `angular_fps`, `fvs`, and
  `static_cover` selectors;
- selector configuration files, deterministic tie-breaking, and run metadata.

Do not claim that FVS or Random runs have already been completed unless their
manifests, logs, and metrics are committed.

## References

- Xiao et al. 2024. NeRF Director: Revisiting View Selection in Neural Volume
  Rendering. CVPR. https://openaccess.thecvf.com/content/CVPR2024/papers/Xiao_NeRF_Director_Revisiting_View_Selection_in_Neural_Volume_Rendering_CVPR_2024_paper.pdf
- Chen et al. 2026. Coverage Optimization for Camera View Selection. CVPR.
  https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_Coverage_Optimization_for_Camera_View_Selection_CVPR_2026_paper.pdf
- Yang et al. 2026. DirectFisheye-GS: Enabling Native Fisheye Input in Gaussian
  Splatting with Cross-View Joint Optimization. CVPR.
  https://openaccess.thecvf.com/content/CVPR2026/html/Yang_DirectFisheye-GS_Enabling_Native_Fisheye_Input_in_Gaussian_Splatting_with_Cross-View_CVPR_2026_paper.html
