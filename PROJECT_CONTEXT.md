# TRDP Final — Project Context

## Scope and motivation

This project studies **native fisheye Gaussian Splatting** under limited
training-view availability. It asks whether selection principles developed for
perspective-camera neural rendering transfer to fisheye imagery, where strong
peripheral distortion and a wide field of view may change what makes a camera
view informative.

The practical target is not merely to use fewer photographs. It is to identify
which view-selection assumptions remain useful for fisheye reconstruction,
which fail, and why. This follows earlier TRDP observations that methods which
work for conventional perspective imagery cannot be assumed to work unchanged
with fisheye Gaussian Splatting.

**Confirmed current scope:** finish and analyse the Globe study before deciding
whether to extend the final selection matrix to Chairs or Flowers.

## Research questions

**Main RQ.** How do training-view availability and selection strategies
influence native-fisheye Gaussian Splatting reconstruction, and to what extent
do selection principles developed for perspective imaging remain effective?

- **RQ1 — view scarcity.** How does reconstruction quality change as the
  number of training views decreases?
- **RQ2 — spatial distribution.** At a fixed budget, does deliberate spatial
  diversity improve over Random selection?
- **RQ3 — scene-aware transfer.** Do perspective-literature scene-aware
  selection principles improve native fisheye reconstruction, and are their
  gains consistent in direction and scale with perspective evidence?

**Working hypotheses, not results:** broad pose diversity may beat random
selection; scene-aware coverage may add value beyond pose-only diversity; the
size or sign of these effects may differ for fisheye inputs.

## Methodological foundations

- **3D Gaussian Splatting:** Kerbl et al. (2023), the radiance-field backbone.
- **DirectFisheye-GS:** Yang et al. (CVPR 2026), which supports native fisheye
  camera projection and Cross-View Joint Optimization (CVO).
- **NeRF Director / FVS:** Xiao et al. (CVPR 2024), a fixed-subset method that
  combines camera separation with photogrammetric separation from shared
  feature tracks.
- **COVER:** Chen et al. (CVPR 2026), an active coverage-optimization
  principle. This project does **not** claim to reproduce published active
  COVER numerically; its static selector is a pre-training COLMAP-based proxy.

Perspective-paper figures are contextual evidence, not directly poolable
numbers: datasets, cameras, backbones, budgets, and test protocols differ.
Compare **method-vs-Random effects** with all such differences stated.

## Reconstruction and selection terminology

- **COLMAP reconstruction:** frozen calibrated camera poses/intrinsics and a
  sparse point cloud. It is the common coordinate system and initialization
  geometry; it is not the RGB test ground truth.
- **Train images:** selected RGB images presented during GS optimization.
- **Held-out test images / novel views:** real RGB images never used as training
  images; the trained scene is rendered at their frozen COLMAP cameras and
  compared with their RGB images.
- **Full-view reference:** all eligible non-test images train the same method.
  It is an upper reference for this fixed reconstruction/test protocol, not an
  oracle for a sparse-COLMAP study.
- **CVO reciprocal preset:** DirectFisheye-GS cross-view joint optimization
  configuration used consistently in the primary matrix.
- **Selector seed:** chooses a Random subset. **Training seed:** initializes
  model training. They are distinct; primary runs use training seed 0.

## Selection methods in the final matrix

| Method | Type | Principle | Status of interpretation |
|---|---|---|---|
| Random | Common baseline | Sample candidate train images without replacement | Three selector seeds per budget |
| Uniform PCA-angle | Pose-only control | Evenly spaced camera-centre azimuths on the first two PCA axes | Common scarcity baseline |
| 3D angular FPS | Pose-only control | Greedy farthest-point selection over camera directions | Spatial-diversity reference |
| FVS / NeRF Director | Published scene-aware method | Camera and shared COLMAP-track separation | Pipeline pending review |
| Static COVER-inspired | Project method | Frozen COLMAP point visibility and point-to-camera direction diversity, selected fully before training | Coverage-principle transfer; not active COVER |

Do not call the static selector “COVER” without the qualifier
**COVER-inspired**. It is distinct from both CVO and camera-path sector
coverage (such as contiguous 90°/180° pilots).

## Data, scenes, and preprocessing

- Dataset family: **FisheyeNeRF / SCNeRF** fisheye scenes.
- Final-study scene currently: **Globe** — 189 eligible training candidates and
  27 frozen held-out test images.
- Earlier validated scene: **Chairs** — 28 held-out test images in the
  full-view baseline.
- Reference implementation scene: **Flowers** — 149 images, 130 frozen
  candidates, 19 held-out tests; private frozen COLMAP archive is not in Git.

`convert.py`/COLMAP preprocessing generated native-fisheye scene inputs and
the frozen full-scene geometry. The held-out RGB images are excluded from GS
training, but the full-scene COLMAP geometry is test-assisted. This must be
reported as a limitation: the current study evaluates **selection for GS given
frozen full geometry**, not end-to-end sparse reconstruction.

## Infrastructure

- Git repository: `https://github.com/sofiacostap/TRDP_fisheyeGS`
- Shared CREMI data/run root:
  `/net/travail/sacosta/trdp-fisheyeGS/`
- Separate small control clone on CREMI:
  `/net/cremi/sacosta/TRDP_fisheyeGS-control/`
- Main selection engine:
  `/net/travail/sacosta/trdp-fisheyeGS/repo/DirectFisheye-GS-selection-study`
- Environment:
  `/net/travail/sacosta/trdp-fisheyeGS/env/dfgs`

Verified environment record: Python 3.12.11, PyTorch 2.8.0+cu126, CUDA 12.6,
GCC 12.4. It can be activated on compatible NVIDIA CREMI hosts with:

```bash
source /net/travail/sacosta/trdp-fisheyeGS/metadata/setup/jessica_activate.sh
```

The repository tracks code, manifests, compact metrics, and documentation —
not raw datasets, checkpoints, dense renders, or large point clouds.

## Information that remains unverified

- The partner’s FVS pipeline and its exact implementation requirements have
  not yet been reviewed or integrated.
- No current claim may state a final cross-scene or fisheye-vs-perspective
  effect until the planned Globe matrix is complete and analysed.
