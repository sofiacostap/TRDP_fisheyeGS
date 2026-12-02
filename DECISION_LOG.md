# TRDP Final — Decision Log

| Decision | Rationale | Status / change history |
|---|---|---|
| Use DirectFisheye-GS with native fisheye input and reciprocal CVO | Keeps the study tied to the target fisheye method | Active |
| Freeze full-scene COLMAP and one held-out test split per scene | Isolates view selection from pose/geometry variation | Active; limitation is test-assisted geometry |
| Evaluate all held-out test cameras | A single render is diagnostic only; aggregate testing measures novel-view performance | Active |
| Use 30k iterations, batch size 2, training seed 0 | Established full-baseline settings; controls optimization variation | Active |
| Separate selector seed from training seed | Random needs subset variability without conflating model initialization | Active; Random selector seeds 0/1/2, training seed 0 |
| Use Random as the common comparator | Enables within-fisheye comparison and effect-based contextual comparison with perspective literature | Active |
| Retain PCA-angle and angular FPS | They are interpretable pose-only controls separating spatial diversity from scene-aware evidence | Active |
| Use FVS and Static COVER-inspired as scene-aware methods | They represent published fixed-subset FVS and a frozen-geometry coverage-principle transfer | Active; FVS not yet integrated |
| Do not call the static selector published COVER | Static pre-training selection differs from active sequential COVER | Active |
| Start the final matrix on Globe only | Prevents multiplying incomplete method choices across scenes before one complete analysis | Active |
| Use budgets 12, 24, 48, 96 | Covers severe to moderate scarcity and connects to completed calibration | Active |
| Run Random three times per budget | Provides subset-selection variation and a mean/std baseline | Active |
| Keep earlier contiguous 90°/180° coverage work outside final matrix | It studies camera-path sector coverage, not the final selector comparison | Supersedes earlier plan to emphasize coverage sectors |
| Do not extend final matrix to Chairs/Flowers yet | Globe must be complete and reviewed first | Supersedes earlier multi-scene-first plan |
| Do not rerun Flowers merely for reproduction | Flowers reference package/inputs are already prepared; priority is shared selector comparison and Globe completion | Active |
| Store raw data and large outputs outside Git | Git should remain portable; CREMI shared storage holds runs/checkpoints/renders | Active |

## Rejected or deferred alternatives

- **End-to-end sparse COLMAP as the primary study:** deferred. It answers a
  different question because changing COLMAP changes camera/geometry quality as
  well as GS training data.
- **A claimed numerical reproduction of published active COVER:** rejected.
  The project’s static pre-training selector is not algorithmically identical.
- **Pooling raw fisheye and perspective PSNR:** rejected. Only matched
  method-over-Random effects are meaningful contextual comparisons.
- **FVS GPU runs before pipeline review:** deferred to avoid incomparable or
  irreproducible results.
- **Multiple model-training seeds for every method:** pending supervisor-level
  decision; not part of the current primary matrix.
