# Reference report content contract

Reference: `C:\Users\SOFIA\Documents\TRDP\flowers\Flowers_Experiment_Summary_Report.docx`.

The new report follows the reference's information architecture rather than its
full page-by-page visual template: title and executive summary; common setup;
three selectors; one mean-metric table per scene and view budget; matched
held-out visual examples; findings and limitations; method sources and next
steps. The reference's larger best/median/worst per-method image grids are not
reproduced because this meeting report covers two scenes and only 12/24 views.

Source-derived content constraints:

- Describe PCA angle, 3D angular FPS, and the static coverage adaptation
  distinctly.
- State that coverage is COVER-inspired and not the published COVER algorithm.
- State that frozen full-scene COLMAP geometry is test-assisted while test RGB
  and test observation tracks are excluded from selector and training inputs.
- Report PSNR and SSIM as higher-is-better and LPIPS as lower-is-better.
- Present results within scene, not as a raw metric comparison between scenes.
- Mark the completed study as seed 0 and reserve broader claims pending repeat
  seeds.
