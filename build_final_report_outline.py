from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = r"C:\Users\SOFIA\Documents\ChatGPT\TRDP\DirectFisheyeGS_Final_Report_Outline_Draft.docx"

Navy = '17365D'; Teal = '1E8C7A'; Pale = 'EEF4F8'; Light = 'F7F9FB'; Grey = 'D9D9D9'; Yellow = 'FFF2CC'

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def set_cell_border(cell, color=Grey):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr(); borders = tcPr.first_child_found_in('w:tcBorders')
    if borders is None:
        borders = OxmlElement('w:tcBorders'); tcPr.append(borders)
    for edge in ('top','left','bottom','right','insideH','insideV'):
        tag = 'w:' + edge; element = borders.find(qn(tag))
        if element is None: element = OxmlElement(tag); borders.append(element)
        element.set(qn('w:val'),'single'); element.set(qn('w:sz'),'4'); element.set(qn('w:color'),color)

def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr(); el = OxmlElement('w:tblHeader'); el.set(qn('w:val'),'true'); trPr.append(el)

def keep_with_next(paragraph):
    pPr = paragraph._p.get_or_add_pPr(); el = OxmlElement('w:keepNext'); pPr.append(el)

def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run('Page ')
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); run._r.addnext(fld)

def add_title(doc, text, subtitle=None):
    p = doc.add_paragraph(style='Title'); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text); r.font.color.rgb = RGBColor(0,0,0)
    if subtitle:
        p = doc.add_paragraph(); p.style = doc.styles['Subtitle']; p.paragraph_format.space_after = Pt(20)
        r = p.add_run(subtitle); r.font.color.rgb = RGBColor(75,92,112)

def add_heading(doc, text, level=1):
    p = doc.add_heading(text, level=level); keep_with_next(p); return p

def add_body(doc, text, bold_lead=None):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(7); p.paragraph_format.line_spacing = 1.12
    if bold_lead:
        p.add_run(bold_lead).bold = True
    p.add_run(text); return p

def add_bullets(doc, items, level=0):
    for item in items:
        p = doc.add_paragraph(style='List Bullet' if level == 0 else 'List Bullet 2')
        p.paragraph_format.space_after = Pt(3); p.add_run(item)

def add_table(doc, headers, rows, widths=None, font_size=9):
    table = doc.add_table(rows=1, cols=len(headers)); table.alignment = WD_TABLE_ALIGNMENT.CENTER; table.style = 'Table Grid'
    table.autofit = False
    hdr = table.rows[0]; set_repeat_table_header(hdr)
    for i,h in enumerate(headers):
        c = hdr.cells[i]; c.text = h; shade(c,Navy); set_cell_border(c)
        if widths: c.width = Inches(widths[i])
        for p in c.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs: r.font.bold=True; r.font.color.rgb=RGBColor(255,255,255); r.font.size=Pt(font_size)
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    for ri,row in enumerate(rows):
        cells = table.add_row().cells
        for i,val in enumerate(row):
            c = cells[i]; c.text = str(val); set_cell_border(c)
            if widths: c.width = Inches(widths[i])
            if isinstance(val,str) and val.startswith('[TO FILL]'): shade(c,Yellow)
            elif ri % 2: shade(c,Pale)
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(1); p.paragraph_format.space_before = Pt(1)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i >= 2 else WD_ALIGN_PARAGRAPH.LEFT
                for r in p.runs: r.font.size=Pt(font_size)
            c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return table

doc = Document()
sec = doc.sections[0]; sec.top_margin = Inches(0.7); sec.bottom_margin = Inches(0.65); sec.left_margin = Inches(0.75); sec.right_margin = Inches(0.75)
styles = doc.styles
styles['Normal'].font.name = 'Aptos'; styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'),'Aptos'); styles['Normal'].font.size = Pt(10.5)
for name,size in [('Title',26),('Subtitle',13),('Heading 1',16),('Heading 2',12.5),('Heading 3',11)]:
    st=styles[name]; st.font.name='Aptos'; st._element.rPr.rFonts.set(qn('w:eastAsia'),'Aptos'); st.font.size=Pt(size); st.font.color.rgb=RGBColor(0,0,0)
for section in doc.sections:
    footer = section.footer.paragraphs[0]; add_page_number(footer)

add_title(doc, 'Smart Training View Selection for Fisheye Gaussian Splatting', 'Final report outline and working methodology')
add_body(doc, 'This document fixes the report structure, core research question, evaluation logic, and result-recording scheme for the final month of the TRDP project. It should be updated as the literature review and remaining experiments are completed.')

add_heading(doc, '1 Executive summary')
add_body(doc, 'This project studies whether image-selection methods developed for regular perspective-camera reconstruction remain useful when the input imagery is fisheye. The practical problem is that a Gaussian Splatting pipeline may have a limited training-image budget, so the choice of views may matter as much as the number of views.')
add_body(doc, 'The project does not treat the current full-scene COLMAP reconstruction as an end-to-end sparse-capture solution. Instead, it evaluates how existing and proposed training-view-selection methods behave when adapted to native fisheye scenes under a common DirectFisheye-GS protocol. The final contribution will be a comparative review and empirical study identifying which selection principles transfer to fisheye, which fail, and what adaptation is required.')

add_heading(doc, '2 Research motivation and continuity with previous TRDP work')
add_body(doc, 'During the previous TRDP work, methods and assumptions that are effective for regular perspective imagery did not always transfer directly to fisheye Gaussian Splatting. Fisheye imagery changes projection geometry, image distortion, overlap patterns, and the relationship between camera motion and pixel coverage. This motivates a targeted investigation rather than assuming that a view-selection result reported for regular cameras will hold for fisheye cameras.')
add_body(doc, 'The present work follows that observation. It asks not simply whether a method improves a score, but whether its underlying selection principle remains valid under fisheye imaging, and if not, what part of the method requires adaptation.')

add_heading(doc, '3 Research question and objectives')
add_heading(doc, '3.1 Primary research question', level=2)
add_body(doc, 'At a fixed training-view budget, which smart view-selection methods improve held-out novel-view quality for native fisheye DirectFisheye-GS scenes, and how do their gains and failure modes differ from evidence reported for regular perspective imagery?')
add_heading(doc, '3.2 Objectives', level=2)
add_bullets(doc, [
    'Review 3 to 4 view-selection methods from regular-camera reconstruction, Gaussian Splatting, active view selection, or related sparse-reconstruction literature.',
    'Adapt each selected method to a common native-fisheye DirectFisheye-GS protocol without changing unrelated training variables.',
    'Compare methods at shared image budgets and against a pose-only PCA-angle baseline.',
    'Measure whether each method transfers, partially transfers after adaptation, or fails on fisheye scenes.',
    'Explain results using method assumptions, fisheye projection, camera-path geometry, scene visibility, and observed error patterns.',
    'Compare normalised within-scene improvements with regular-camera papers while avoiding unsupported comparisons of raw metric values across datasets.'
])
add_heading(doc, '3.3 Claims this report can and cannot make', level=2)
add_table(doc, ['Claim type','Permitted conclusion'], [
    ['Supported by completed or planned study','A method improves or worsens performance relative to the matched baseline on the same fisheye scene, budget, split, and training protocol.'],
    ['Supported only after literature audit','A method transfers better or worse to fisheye than reported under a specified regular-camera protocol, based on normalised effect sizes and stated comparability limits.'],
    ['Not supported by current protocol','Fisheye is universally better or worse than perspective imagery, or one paper has a higher raw PSNR than another because of camera model alone.'],
    ['Future-work claim','A method enables end-to-end sparse capture. This requires sparse or sequential pose and geometry estimation, which is outside the current shared-geometry protocol.']
], [1.7,9.9], 9)

add_heading(doc, '4 Related work and method selection review')
add_body(doc, 'This section will become the state-of-the-art review. The final method set should contain at least three methods with clearly documented assumptions. Methods may differ in whether they use camera poses, sparse scene points, predicted visibility, learned features, or adaptive acquisition. They do not need to be identical algorithms, but each must be evaluated under an explicit adapted protocol.')
add_table(doc, ['Method','Original paper and setting','Information required','Adaptation to fisheye','Status'], [
    ['PCA-angle baseline','Internal deterministic pose baseline','Camera centres only','Use a PCA-fitted plane through frozen fisheye camera centres','Implemented'],
    ['3D angular FPS','PointNet++-inspired pose-diversity baseline','Camera centres and a scene reference point','Use 3D camera direction rather than planar angle','Implemented'],
    ['Static visibility and direction selector','Custom static COLMAP proxy inspired by COVER','COLMAP sparse points, observation tracks, point-to-camera directions','Use frozen native-fisheye COLMAP scene geometry; exclude test tracks','Implemented'],
    ['Method 2','[TO FILL: paper, year, task and camera model]','[TO FILL]','[TO FILL: exact fisheye adaptation]','Candidate'],
    ['Method 3','[TO FILL: paper, year, task and camera model]','[TO FILL]','[TO FILL: exact fisheye adaptation]','Candidate'],
    ['Method 4 optional','[TO FILL: paper, year, task and camera model]','[TO FILL]','[TO FILL: exact fisheye adaptation]','Candidate']
], [1.55,2.55,2.05,3.55,1.0], 8.2)
add_body(doc, 'Method-selection rule. A method is eligible only if its required inputs are available or an adaptation is specified before experiments begin. The report will not label a custom proxy as a reproduction of a published algorithm. In particular, the current static selector is inspired by COVER but is not the published adaptive COVER algorithm.')

add_heading(doc, '5 Methodology')
add_heading(doc, '5.1 Dataset and scenes', level=2)
add_body(doc, 'The empirical study uses native fisheye scenes from FisheyeNeRF: Flowers, Chairs, and Globe. Flowers is the partner reference experiment. Chairs and Globe extend the coordinated protocol to two additional scenes with different scene structure and appearance.')
add_table(doc, ['Scene','Full COLMAP images','Candidate training images','Fixed test images','Role'], [
    ['Flowers','149','130','19','Reference implementation and cross-scene comparison'],
    ['Chairs','219','191','28','New fisheye evaluation scene'],
    ['Globe','216','189','27','New fisheye evaluation scene']
], [1.25,1.5,1.85,1.4,4.3], 9)
add_heading(doc, '5.2 Common controlled protocol', level=2)
add_bullets(doc, [
    'Native fisheye images; no image undistortion.',
    'Frozen full-scene COLMAP cameras, poses, and sparse point cloud for the current selection study.',
    'Fixed held-out test split within each scene.',
    'DirectFisheye-GS training with 30,000 iterations, batch size 2, CVO reciprocal preset, and final EMA evaluation.',
    'The selected training-view manifest is the controlled variable; each manifest records image names, method, budget, geometry identity, and deterministic tie-breaking.',
    'Test RGB images are never training targets. Test-image observation tracks are excluded from the static selector. The full COLMAP geometry remains test-assisted and must be reported as a limitation.'
])
add_heading(doc, '5.3 Budgets and repetitions', level=2)
add_body(doc, 'The primary cross-method budgets are 12 and 24 views. Twelve views represents an extreme sparse condition. Twenty-four views represents an intermediate sparse condition where reconstructions remain useful but leave room for selection to matter. The Flowers reference additionally contains 48 and 96 views. The final report will state clearly whether Chairs and Globe are extended to those budgets or whether the cross-method study remains limited to 12 and 24 views.')
add_body(doc, 'A seed-one repeat of the primary PCA-angle and static-selector 24-view conditions for Chairs and Globe is planned to test the stability of the observed seed-zero gains. The view subset must remain identical across seed repeats; only training randomisation changes.')
add_heading(doc, '5.4 Evaluation metrics', level=2)
add_bullets(doc, [
    'PSNR, higher is better: pixel-level fidelity.',
    'SSIM, higher is better: structural similarity.',
    'LPIPS, lower is better: perceptual distance.',
    'Matched held-out renders and spatial error maps: qualitative evidence of where errors occur.',
    'Method efficiency record: wall-clock time, selected-view count, and any additional preprocessing required by the method.'
])

add_heading(doc, '6 Fair fisheye and regular-camera comparison')
add_body(doc, 'Raw PSNR, SSIM, and LPIPS values from different papers must not be averaged or directly ranked. They depend on the scene, camera trajectory, resolution, rendering protocol, test split, optimisation budget, and implementation. A perspective paper with higher raw PSNR than this project does not show that perspective cameras outperform fisheye cameras.')
add_body(doc, 'The fair comparison unit is the within-scene improvement over a matched baseline. For each method and scene, the report will calculate the difference from the same-budget baseline and then compare the distribution of those relative effects across fisheye and regular-camera evidence.')
add_table(doc, ['Quantity','Definition','Use'], [
    ['PSNR gain','PSNR method minus PSNR matched baseline, in dB','Primary relative effect for the same scene and budget'],
    ['MSE reduction from PSNR gain','1 minus 10 raised to minus PSNR gain divided by 10','More interpretable percentage change in pixel error; report only when the same test protocol is used'],
    ['SSIM change','SSIM method minus SSIM matched baseline','Structural-effect comparison within a scene'],
    ['LPIPS change','LPIPS method minus LPIPS matched baseline; lower is better','Perceptual-effect comparison within a scene'],
    ['Full-reference gap recovery','Method minus baseline divided by full-view reference minus baseline','Optional normalisation when a matched full-view reference exists']
], [2.05,4.25,3.95], 8.5)
add_body(doc, 'The literature comparison will therefore be narrative and stratified, not a pooled raw-score average. For each external paper, record its camera model, dataset, scene type, view budget, test protocol, baseline, method assumptions, and reported improvement. Compare only methods that address a sufficiently similar selection problem. Any remaining differences must be stated as limitations.')

add_heading(doc, '7 Analysis plan')
add_heading(doc, '7.1 Quantitative analysis', level=2)
add_bullets(doc, [
    'Report global PSNR, SSIM, and LPIPS for every scene, method, budget, and seed.',
    'Report the change from PCA-angle baseline at the same scene and budget.',
    'For repeated seeds, report mean, standard deviation, and per-seed values. Do not make strong conclusions from a single run.',
    'Compare 12-view and 24-view behaviour to determine whether an effect depends on image scarcity.',
    'Where available, compare method gains at 48 and 96 views to determine whether a method remains useful closer to the full-view condition.'
])
add_heading(doc, '7.2 Qualitative and causal analysis', level=2)
add_body(doc, 'For each method, inspect matched novel-view renders and error maps. The analysis will connect the observed result to a method assumption rather than merely reporting which metric is higher. The final discussion will use statements of the following form:')
add_bullets(doc, [
    'The method transfers to fisheye because its use of camera direction or point visibility remains meaningful under wide field-of-view projection.',
    'The method transfers only after adaptation because a regular-camera assumption, such as planar azimuth, must be replaced by a fisheye-appropriate camera or ray representation.',
    'The method fails or weakens because its geometric proxy does not reflect fisheye overlap, wide-angle distortion, irregular camera trajectories, or scene-specific occlusion.',
    'The method has a trade-off: it improves one metric or scene regime but increases preprocessing cost, depends on privileged geometry, or is unstable across seeds.'
])
add_heading(doc, '7.3 Required figures', level=2)
add_bullets(doc, [
    'Per-scene grouped bars or point plots for PSNR, SSIM, and LPIPS at each budget.',
    'Improvement-over-PCA plots, with one point per scene and method.',
    'Representative matched held-out renders and error maps.',
    'Method-input diagram showing pose-only, static COLMAP-based, and any proposed method inputs.',
    'Literature comparison table grouped by perspective versus fisheye camera model and static versus adaptive selection.'
])

add_heading(doc, '8 Results record')
add_body(doc, 'Table 1 records all currently available selection-study results. Yellow cells indicate results or metadata to be filled after the remaining methods and repetitions are complete. The rows labelled PCA uniform count study at 48 and 96 are calibration results, not a completed cross-method comparison for Chairs and Globe.')
headers = ['Scene','Budget','Method','PSNR','SSIM','LPIPS','Seed','Status']
rows = [
['Flowers',12,'PCA-angle', '17.007','0.4356','0.4506','0','Complete'],
['Flowers',12,'3D angular FPS','16.485','0.4247','0.4557','0','Complete'],
['Flowers',12,'Static selector','17.367','0.4848','0.4197','0','Complete'],
['Flowers',24,'PCA-angle','18.422','0.5109','0.3978','0','Complete'],
['Flowers',24,'3D angular FPS','18.992','0.5501','0.3701','0','Complete'],
['Flowers',24,'Static selector','19.194','0.5683','0.3630','0','Complete'],
['Flowers',48,'PCA-angle','20.113','0.6087','0.3361','0','Complete'],
['Flowers',48,'3D angular FPS','20.492','0.6223','0.3254','0','Complete'],
['Flowers',48,'Static selector','20.681','0.6402','0.3080','0','Complete'],
['Flowers',96,'PCA-angle','21.148','0.6615','0.3023','0','Complete'],
['Flowers',96,'3D angular FPS','21.458','0.6710','0.2952','0','Complete'],
['Flowers',96,'Static selector','21.582','0.6773','0.2896','0','Complete'],
['Chairs',12,'PCA-angle','19.359','0.7246','0.3212','0','Complete'],
['Chairs',12,'3D angular FPS','18.780','0.7252','0.3085','0','Complete'],
['Chairs',12,'Static selector','19.354','0.7343','0.2997','0','Complete'],
['Chairs',24,'PCA-angle','19.905','0.7607','0.2827','0','Complete'],
['Chairs',24,'3D angular FPS','19.543','0.7684','0.2783','0','Complete'],
['Chairs',24,'Static selector','22.265','0.8129','0.2406','0','Complete'],
['Globe',12,'PCA-angle','18.101','0.5779','0.4027','0','Complete'],
['Globe',12,'3D angular FPS','17.874','0.5738','0.4122','0','Complete'],
['Globe',12,'Static selector','17.792','0.5838','0.3911','0','Complete'],
['Globe',24,'PCA-angle','20.211','0.6646','0.3296','0','Complete'],
['Globe',24,'3D angular FPS','19.956','0.6467','0.3462','0','Complete'],
['Globe',24,'Static selector','20.748','0.6871','0.3099','0','Complete'],
['Chairs',48,'PCA uniform count study','22.445','0.8276','0.2328','0','Calibration only'],
['Chairs',96,'PCA uniform count study','24.622','0.8688','0.2110','0','Calibration only'],
['Globe',48,'PCA uniform count study','22.100','0.7440','0.2768','0','Calibration only'],
['Globe',96,'PCA uniform count study','23.327','0.7774','0.2614','0','Calibration only'],
]
add_table(doc, headers, rows, [0.9,0.6,1.65,0.72,0.72,0.72,0.45,1.3], 7.6)

add_heading(doc, '9 Planned result matrix')
add_body(doc, 'This matrix is the operational checklist for the remaining month. The team should fill the method names only after the literature review identifies the final candidates. Each selected method must have a documented input requirement and a frozen manifest or equivalent reproducible selection record.')
planned=[]
for scene in ['Flowers','Chairs','Globe']:
    for budget in [12,24]:
        for method in ['PCA-angle baseline','3D angular FPS','Static selector','Method 2','Method 3','Method 4 optional']:
            status = 'Complete' if (method in ['PCA-angle baseline','3D angular FPS','Static selector'] and ((scene=='Flowers') or (scene in ['Chairs','Globe']))) else '[TO FILL: planned or not selected]'
            planned.append([scene,budget,method,status,'[TO FILL: manifest ID]','[TO FILL: seed 0 and seed 1]'])
add_table(doc, ['Scene','Budget','Method','Run status','Manifest or code ID','Seeds'], planned, [0.95,0.65,2.05,2.0,2.35,1.2], 7.7)

add_heading(doc, '10 Discussion structure')
add_bullets(doc, [
    'What transferred: identify selection principles that show stable fisheye gains at the same budget.',
    'What did not transfer: identify assumptions that fail, including planar camera-path assumptions, inadequate handling of wide field of view, or dependence on regular-view overlap patterns.',
    'What adaptation was necessary: document each change to camera representation, scoring function, visibility computation, or selection constraint.',
    'What remains uncertain: seed sensitivity, scene dependence, incomplete 48/96 cross-method results, and test-assisted full-scene geometry.',
    'What follows: propose sparse-COLMAP or scout-and-select as separate future work, not as a claim supported by the current protocol.'
])

add_heading(doc, '11 Work plan to report deadline')
add_table(doc, ['Workstream','Owner','Deliverable','Decision rule'], [
['Literature review','Both partners','Method comparison table with camera model, task, inputs, budget, baseline, metric, and reported effect','Select 3 to 4 methods with feasible fisheye adaptation'],
['Protocol freeze','Both partners','Final method list, manifests, seeds, test lists, hardware and command record','No method-specific parameter changes without documentation'],
['Experiments','Both partners','Completed result matrix and saved renders','Run all selected methods under the common protocol; repeat primary 24-view conditions at seed 1'],
['Analysis','Sofia leads with Shihab review','Metrics, plots, error maps, and method-versus-baseline deltas','Make within-scene claims first; use regular-camera evidence only through documented normalised effects'],
['Writing','Both partners','Final report sections and appendix','Separate established results, interpretation, limitations, and future work']
], [1.3,1.25,4.35,3.5], 8.4)

add_heading(doc, '12 References and evidence log')
add_body(doc, 'Complete this section during the literature review. Every external method must include a primary citation and the experimental conditions needed to assess comparability.')
add_bullets(doc, [
    'Yang et al. DirectFisheye GS Enabling Native Fisheye Input in Gaussian Splatting. 2026.',
    'Qi et al. PointNet Plus Plus Deep Hierarchical Feature Learning on Point Sets in a Metric Space. NeurIPS 2017.',
    'Chen et al. Coverage Optimization for Camera View Selection. 2026. Verify final publication details before submission.',
    '[TO FILL: Method 2 primary paper]',
    '[TO FILL: Method 3 primary paper]',
    '[TO FILL: perspective-camera baseline papers used only for normalised comparison]'
])

doc.save(OUT)
print(OUT)
