# Globe verification, 2026-12-04

25/29 Globe conditions are artifact-verified. Four FVS conditions remain.

| Condition | Selector seed | PSNR (dB) | SSIM | LPIPS |
|---|---:|---:|---:|---:|
| Random 12 | 0 | 17.8731511 | 0.5629253 | 0.4101681 |
| Random 12 | 1 | 18.1687323 | 0.5976817 | 0.3934445 |
| Random 12 | 2 | 16.6199722 | 0.5318827 | 0.4417704 |
| Random 24 | 0 | 19.4935859 | 0.6427487 | 0.3490162 |
| Random 24 | 1 | 20.2514294 | 0.6665761 | 0.3295611 |
| Random 24 | 2 | 19.2940477 | 0.6403685 | 0.3572532 |
| Random 48 | 0 | 21.8014219 | 0.7285992 | 0.2839769 |
| Random 48 | 1 | 21.9570888 | 0.7342521 | 0.2826380 |
| Random 48 | 2 | 21.8611256 | 0.7228842 | 0.2938323 |
| Random 96 | 0 | 23.5233324 | 0.7789925 | 0.2581624 |
| Random 96 | 1 | 23.2515534 | 0.7775684 | 0.2574128 |
| Random 96 | 2 | 23.9043719 | 0.7776807 | 0.2624328 |
| FPS 48 | — | 21.6752140 | 0.7313265 | 0.2921743 |
| Static COVER-inspired 96 | — | 23.4831812 | 0.7849025 | 0.2549890 |

| Random budget | PSNR (dB) | SSIM | LPIPS |
|---:|---:|---:|---:|
| 12 | 17.5540 ± 0.8222 | 0.5642 ± 0.0329 | 0.4151 ± 0.0245 |
| 24 | 19.6797 ± 0.5051 | 0.6499 ± 0.0145 | 0.3453 ± 0.0142 |
| 48 | 21.8732 ± 0.0785 | 0.7286 ± 0.0057 | 0.2868 ± 0.0061 |
| 96 | 23.5598 ± 0.3279 | 0.7781 ± 0.0008 | 0.2593 ± 0.0027 |

Values are mean ± sample SD across three selector seeds. All 14 audited runs passed frozen manifest membership, zero overlap, common 27-view held-out split, final checkpoint and point cloud, matched render/target pairs, and per-view, aggregate, and final log metric consistency checks.

Under the shared CREMI study root, evidence resides in `results/selection-study/`, `logs/selection-study/`, and `manifests/selection-study/globe/`. Random run IDs follow `globe_random_<views>views_cvo_recip_trainseed0_selectseed<seed>_v1`. The two other IDs are `globe_angular_fps_48views_cvo_recip_trainseed0_v1` and `globe_coverage_96views_cvo_recip_trainseed0_v1`.

Launcher traces confirm batch size 2, reciprocal CVO, 30,000 iterations and training seed 0 for Random 24 seeds 1–2, all Random 48 and 96 seeds, and Static COVER-inspired 96. The audit output included no matching launch trace for Random 12 seeds 0–2, Random 24 seed 0, or FPS 48. Their artifact checks passed. The launcher configuration and run naming provide indirect provenance for these settings.
