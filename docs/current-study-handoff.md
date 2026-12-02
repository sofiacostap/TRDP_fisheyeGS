# Current Globe experiment handoff

## Scope

This is the active experiment plan. Work exclusively on the Globe scene until
the complete Globe analysis is reviewed. Do not extend the final selection
study to Chairs or Flowers yet.

The study contains 29 conditions: one completed full-view reference and 28
fixed-subset selection conditions. Four Uniform PCA conditions and the
full-view reference are already complete. At most 24 additional runs remain,
subject to checking whether earlier FPS and static COVER-inspired runs match
this protocol and can be reused.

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
| Random, selector seed 0 | pending | pending | pending | pending | 4 |
| Random, selector seed 1 | pending | pending | pending | pending | 4 |
| Random, selector seed 2 | pending | pending | pending | pending | 4 |
| 3D angular FPS | audit or run | audit or run | audit or run | audit or run | 4 |
| FVS | pending | pending | pending | pending | 4 |
| Static COVER-inspired | audit or run | audit or run | audit or run | audit or run | 4 |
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

1. Audit prior Uniform PCA, FPS, and static COVER-inspired runs for exact
   compatibility with this protocol.
2. Generate and run all 12 Random manifests.
3. Complete any missing 3D angular-FPS runs.
4. Freeze and run four FVS manifests.
5. Complete any missing static COVER-inspired runs.
6. Analyse Globe before deciding whether to extend to Chairs or Flowers.

## Repository status

Already available in this repository are the shared CREMI environment notes,
frozen Globe test-split context, prior Uniform PCA results, and earlier pilot
materials. Random and FVS manifest/launcher support must be checked or
implemented before claiming that those Globe runs exist.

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
