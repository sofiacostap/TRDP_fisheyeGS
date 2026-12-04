# T001 Globe run verification

Closed 2026-12-03. The corrected xeonphi evidence capture was timestamped 08:25:17 UTC (09:25:17 CET). A subsequent read-only view-order check confirmed exact train and test membership for both runs.

**11/29 Globe conditions verified** as of 2026-12-03. Both runs completed 30,000 iterations. Means across the 27 frozen test views follow.

| Globe condition | PSNR (dB) | SSIM | LPIPS |
|---|---:|---:|---:|
| 3D angular FPS, 96 views | 23.2387 | 0.7750 | 0.2630 |
| Static COVER-inspired, 48 views | 22.6277 | 0.7503 | 0.2711 |

Seed provenance is indirect. The historical launcher at commit `7297d78` used the same variable for the `_seed0_v1` run name and the trainer's `--seed` argument. Neither log includes the exact invocation, and neither saved `cfg_args` records the seed.

## Evidence

All paths below are relative to /net/travail/sacosta/trdp-fisheyeGS/.

| Run ID | Frozen manifest under manifests/selection-study/globe/ |
|---|---|
| globe_angular_fps_96views_cvo_recip_seed0_v1 | globe_angular_fps_96_v1.json |
| globe_coverage_48views_cvo_recip_seed0_v1 | globe_coverage_48_v1.json |

For each run, logs/selection-study/<run ID>.log records evaluation of ours_30000 and successful completion. Under results/selection-study/<run ID>/:

- cfg_args identifies the Globe source, run-specific output and evaluation mode. The matching historical launcher specifies reciprocal CVO, batch size 2 and 30,000 iterations.
- train/ours_30000/view_order.json and test/ours_30000/view_order.json exactly match the corresponding frozen image membership. The 96 or 48 distinct training views exclude all 27 distinct held-out views.
- chkpnt30000.pth and point_cloud/iteration_30000/point_cloud.ply are present and nonempty.
- test/ours_30000/renders/ and test/ours_30000/gt/ contain 27 matching nonempty PNG pairs. per_view_test.json records PSNR, SSIM and LPIPS for those same 27 indices. All six recomputed means agree with results_test.json and round to the logged values.

Both conditions are verified. No outstanding T001 checks.
