const pptxgen = require('pptxgenjs');
const path = require('path');

const pptx = new pptxgen();
pptx.layout = 'LAYOUT_WIDE';
pptx.author = 'Sofia Acosta';
pptx.subject = 'DirectFisheye GS selection study';
pptx.title = 'DirectFisheye GS selection study results';
pptx.company = 'University of Bordeaux';
pptx.lang = 'en-US';
pptx.theme = { headFontFace: 'Aptos Display', bodyFontFace: 'Aptos', lang: 'en-US' };
pptx.defineLayout({ name: 'WIDE_CUSTOM', width: 13.333, height: 7.5 });
pptx.layout = 'WIDE_CUSTOM';

const C = { navy: '17365D', teal: '1E8C7A', muted: '4B5C70', pale: 'EEF4F8', mint: 'E7F2F0', line: 'C9D8E6', white: 'FFFFFF' };
const base = 'C:/Users/SOFIA/Documents/ChatGPT/TRDP/meeting/selection-study-results-2026-11-22/evidence';
const out = 'C:/Users/SOFIA/Documents/ChatGPT/TRDP/DirectFisheyeGS_Selection_Study_Results.pptx';

function addText(slide, text, x, y, w, h, fontSize = 18, color = C.navy, bold = false) {
  slide.addText(text, { x, y, w, h, fontFace: 'Aptos', fontSize, color, bold, margin: 0, breakLine: false, valign: 'mid', fit: 'shrink' });
}
function rect(slide, x, y, w, h, color, line = color) { slide.addShape(pptx.ShapeType.rect, { x, y, w, h, fill: { color }, line: { color: line, transparency: line === color ? 100 : 0, width: 0.5 } }); }
function header(slide, title, subtitle) {
  rect(slide, 0, 0, 13.333, 0.15, C.navy);
  addText(slide, title, 0.75, 0.55, 11.7, 0.5, 27, C.navy, true);
  addText(slide, subtitle, 0.78, 1.18, 11.6, 0.35, 13, C.muted);
}
function cell(slide, text, x, y, w, h, fill, color, bold = false) {
  rect(slide, x, y, w, h, fill, C.line);
  addText(slide, text, x + 0.1, y + 0.08, w - 0.2, h - 0.16, 14, color, bold);
}

{ const s = pptx.addSlide();
  rect(s, 0, 0, 13.333, 0.18, C.navy);
  addText(s, 'Static view selection\nfor DirectFisheye GS', 0.88, 1.55, 8.2, 1.55, 39, C.navy, true);
  addText(s, 'Completed seed 0 comparison across Flowers, Chairs and Globe', 0.92, 3.55, 7.6, 0.6, 20, C.muted);
  addText(s, '12 and 24 training views | native fisheye input | fixed held-out evaluation', 0.92, 5.35, 8.1, 0.35, 15, C.navy);
  rect(s, 9.7, 1.25, 2.7, 4.15, C.mint);
  addText(s, 'Three scenes\n\nThree selection rules\n\nTwelve completed runs', 10.1, 1.75, 1.9, 2.8, 19, C.navy, true);
}

{ const s = pptx.addSlide(); header(s, 'Research question and scope', 'Can a deterministic scene-aware selector improve held-out native-fisheye quality at a fixed image budget?');
  addText(s, 'We compare', 0.8, 2.0, 2.5, 0.35, 21, C.navy, true);
  addText(s, 'PCA angle\n3D angular FPS\nStatic coverage', 0.8, 2.55, 2.7, 1.2, 21, C.navy);
  s.addShape(pptx.ShapeType.line, { x: 4.45, y: 1.9, w: 0, h: 3.2, line: { color: C.line, width: 1 } });
  addText(s, 'What stays fixed', 4.9, 2.0, 3.2, 0.35, 21, C.navy, true);
  addText(s, 'Native fisheye input\nFrozen full-scene COLMAP\nSame held-out test images\n30,000 iterations, CVO reciprocal, seed 0', 4.9, 2.55, 3.8, 1.6, 17, C.muted);
  s.addShape(pptx.ShapeType.line, { x: 9.4, y: 1.9, w: 0, h: 3.2, line: { color: C.line, width: 1 } });
  addText(s, 'Completed matrix', 9.8, 2.0, 2.5, 0.35, 21, C.navy, true);
  addText(s, 'Flowers reference\nChairs new runs\nGlobe new runs\n\n2 budgets x 3 methods', 9.8, 2.55, 2.6, 1.7, 17, C.muted);
  addText(s, 'Interpret comparisons within each scene. Raw PSNR is not compared across scenes.', 0.8, 5.9, 10.8, 0.4, 16, C.teal, true);
}

{ const s = pptx.addSlide(); header(s, 'Three deterministic image-selection methods', 'Each method selects a fixed subset before DirectFisheye GS training.');
  const cols = [0.8, 4.62, 8.44];
  [['PCA angle', 'Pose-only reference\n\nProject camera centres into a PCA plane; use equal angular targets and select the nearest unused camera.'], ['3D angular FPS', '3D-direction reference\n\nStart with the most separated camera pair, then repeatedly add the camera farthest from those selected.'], ['Static coverage', 'Scene-aware selector\n\nUse COLMAP point visibility and point-to-camera directions; add the image with the greatest marginal gain.']].forEach((d, i) => { addText(s, d[0], cols[i], 2.0, 3, 0.4, 21, C.navy, true); addText(s, d[1], cols[i], 2.55, 3.1, 2.2, 16, C.muted); if (i < 2) s.addShape(pptx.ShapeType.line, { x: cols[i] + 3.35, y: 1.9, w: 0, h: 3.7, line: { color: C.line, width: 1 } }); });
  addText(s, 'Coverage is a custom static COLMAP adaptation inspired by COVER. It is not the published COVER algorithm.', 0.8, 6.05, 11.3, 0.35, 15, C.teal, true);
}

{ const s = pptx.addSlide(); header(s, 'Common protocol', 'The design changes only the selection rule and image budget within each scene.');
  const rows = [['Scenes', 'Flowers: 130 candidates / 19 tests | Chairs: 191 / 28 | Globe: 189 / 27'], ['Budgets', '12 and 24 selected training images'], ['Geometry', 'Frozen full-scene COLMAP; no image undistortion'], ['Training', '30,000 iterations | batch size 2 | CVO reciprocal | final EMA | seed 0'], ['Limitation', 'Test RGB and tracks excluded, but the frozen geometry was built from all images.']];
  rows.forEach((r, i) => { const y = 1.85 + i * 0.75; if (i % 2 === 0) rect(s, 0.8, y, 11.7, 0.6, C.pale); addText(s, r[0], 1.0, y + 0.12, 2.0, 0.28, 15, C.navy, true); addText(s, r[1], 3.15, y + 0.12, 8.9, 0.32, 14, C.muted); });
}

function resultSlide(title, subtitle, rows, conclusion) { const s = pptx.addSlide(); header(s, title, subtitle); const xs = [1.0, 2.9, 4.78, 6.66, 8.54], widths = [1.9, 1.88, 1.88, 1.88, 2.5]; ['Scene', 'PCA PSNR', 'FPS PSNR', 'Coverage PSNR', 'Coverage - PCA'].forEach((v, i) => cell(s, v, xs[i], 1.8, widths[i], 0.55, C.navy, C.white, true)); rows.forEach((row, j) => row.forEach((v, i) => cell(s, v, xs[i], 2.35 + j * 0.68, widths[i], 0.68, j % 2 ? C.pale : C.white, i === 3 ? C.teal : (i === 0 ? C.navy : C.muted), i === 0 || i === 3))); addText(s, conclusion, 1.0, 4.8, 11, 0.6, 20, C.navy, true); }
resultSlide('24-view comparison across three scenes', 'PSNR higher is better at the fixed 24-image budget.', [['Flowers', '18.422', '18.992', '19.194', '+0.772 dB'], ['Chairs', '19.905', '19.543', '22.265', '+2.360 dB'], ['Globe', '20.211', '19.956', '20.748', '+0.537 dB']], 'Static coverage has the highest PSNR at 24 views in Flowers, Chairs and Globe.');
resultSlide('12-view comparison across three scenes', 'PSNR higher is better at the fixed 12-image budget.', [['Flowers', '17.007', '16.485', '17.367', '+0.360 dB'], ['Chairs', '19.359', '18.780', '19.354', '-0.005 dB'], ['Globe', '18.101', '17.874', '17.792', '-0.310 dB']], 'At 12 views there is no universal winner: the selection effect depends on scene and budget.');

{ const s = pptx.addSlide(); header(s, 'Matched held-out reconstructions at 24 views', 'The same held-out image index appears in each pair; metrics use every frozen test image.');
  const images = [['chairs_test_gt_00000.png', 'Chairs ground truth'], ['chairs_coverage_24views_cvo_recip_seed0_v1/test_render_00000.png', 'Chairs static coverage'], ['globe_test_gt_00000.png', 'Globe ground truth'], ['globe_coverage_24views_cvo_recip_seed0_v1/test_render_00000.png', 'Globe static coverage']];
  images.forEach((im, i) => { const x = 0.8 + i * 3.15; s.addImage({ path: path.join(base, im[0]), x, y: 2.1, w: 2.75, h: 3.05, sizing: { type: 'contain', x, y: 2.1, w: 2.75, h: 3.05 } }); addText(s, im[1], x, 5.25, 2.75, 0.3, 14, C.navy, true); });
  addText(s, 'Chairs coverage: 22.26 dB, 0.813 SSIM, 0.241 LPIPS', 1.0, 6.15, 4.8, 0.32, 15, C.teal, true); addText(s, 'Globe coverage: 20.75 dB, 0.687 SSIM, 0.310 LPIPS', 7.0, 6.15, 4.8, 0.32, 15, C.teal, true);
}

{ const s = pptx.addSlide(); header(s, 'Interpretation and next validation', 'The seed-0 core comparison is complete. The next step determines how broad the claim can be.');
  addText(s, 'What the completed matrix supports', 0.9, 2.0, 5.2, 0.35, 21, C.navy, true); addText(s, 'At 24 views, static coverage improves held-out PSNR over PCA in every scene.\n\nAt 12 views, outcomes vary by scene: no method guarantees improvement at the sparsest budget.', 0.9, 2.55, 5.0, 2.1, 18, C.muted);
  s.addShape(pptx.ShapeType.line, { x: 6.6, y: 1.9, w: 0, h: 3.6, line: { color: C.line, width: 1 } });
  addText(s, 'Next validation', 7.2, 2.0, 3.8, 0.35, 21, C.navy, true); addText(s, 'Repeat PCA angle and static coverage at 24 views with seed 1 for Chairs and Globe.\n\nThis adds four runs and tests whether the 24-view gains survive a different training randomization.', 7.2, 2.55, 4.7, 2.2, 18, C.muted);
  addText(s, 'Meeting question: is this validation sufficient before comparing native-fisheye findings with perspective view-selection literature?', 0.9, 6.05, 11.4, 0.4, 15, C.teal, true);
}

pptx.writeFile({ fileName: out });
