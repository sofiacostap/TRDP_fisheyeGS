from docx import Document
from docx.shared import RGBColor

source = r'C:\Users\SOFIA\Documents\TRDP\DirectFisheyeGS_Final_Report_Outline_Draft.docx'
output = r'C:\Users\SOFIA\Documents\ChatGPT\TRDP\DirectFisheyeGS_Final_Report_Outline_Draft_v2.docx'

doc = Document(source)

def replace_paragraph_text(paragraph, old, new):
    if old in paragraph.text:
        for run in paragraph.runs:
            run.text = ''
        paragraph.add_run(paragraph.text.replace(old, new))

def set_para(paragraph, text):
    for run in paragraph.runs:
        run.text = ''
    paragraph.add_run(text)

# Repair wording and structure while retaining the user's latest framing.
for p in doc.paragraphs:
    if p.text == 'The empirical study uses native fisheye scenes from FisheyeNeRF: Flowers, Chairs, and Globe. All three scenes with different scene structure and appearance.':
        set_para(p, 'The empirical study uses native fisheye scenes from FisheyeNeRF: Flowers, Chairs, and Globe. These scenes provide different scene structure, texture, and camera trajectories.')
    elif p.text.startswith('5.3 Budgets and repetitions'):
        set_para(p, '5.4 Budgets and repetitions')
    elif p.text == '5.4 Evaluation metrics':
        set_para(p, '5.5 Evaluation metrics')
    elif p.text == 'Pot comparing method gains over the baseline across scenes.':
        set_para(p, 'Plot comparing method gains over the baseline across scenes.')
    elif p.text.startswith('A seed-one repeat of the primary PCA-angle'):
        set_para(p, 'Seed policy: run seed 0 for exploratory method screening. Repeat the strongest method and its matched PCA-angle baseline at the primary budget with seed 1 before making a stability claim. The selected-image manifest remains identical across seed repeats; only training randomisation changes.')
    elif p.text.startswith('This section will become the state-of-the-art review.'):
        set_para(p, 'This section will become the state-of-the-art review. PCA-angle and 3D angular FPS are pose-only controls. The substantive benchmark should evaluate at least three smart selection methods drawn from distinct principles: overlap-aware fixed-subset selection, static geometry-aware coverage, and active or information-based selection. Each must have documented assumptions, a primary paper, and an explicit fisheye adaptation.')

# Update method table (Table 1).
t = doc.tables[1]
rows = t.rows
entries = [
    ['PCA-angle baseline', 'Internal deterministic pose baseline', 'Camera centres only', 'Use a PCA-fitted plane through frozen fisheye camera centres', 'Control'],
    ['3D angular FPS', 'PointNet++-inspired pose-diversity baseline', 'Camera centres and a scene reference point', 'Use 3D camera direction rather than planar angle', 'Control'],
    ['Static visibility and direction selector', 'Custom static geometry-aware selector; conceptually related to COVER', 'COLMAP sparse points, training-candidate observation tracks, point-to-camera directions', 'Use native-fisheye COLMAP geometry; exclude test tracks; do not describe as published COVER', 'Implemented'],
    ['NeRF Director FVS', 'Xiao et al., CVPR 2024. Fixed-subset view selection for regular-camera NeRF scenes', 'Candidate camera centres and feature or point overlap between candidate views', 'Compute overlap from frozen COLMAP point IDs and use the paper distance-plus-overlap rule; record weight and starting view', 'Selected'],
    ['Published COVER', 'Chen et al., CVPR 2026. Active coverage optimisation for camera view selection', 'Candidate camera poses, geometry proxy, and sequential coverage state', 'Define a discrete fisheye candidate-view adaptation; report it as an adaptation, not identical reproduction, unless all paper assumptions are reproduced', 'Selected pending feasibility'],
    ['Progressive camera placement optional', 'Kopanas and Drettakis, VMV 2023. Observation frequency and angular uniformity', 'Candidate poses and reconstructed point or surface visibility', 'Adapt its next-best-view score to discrete fisheye candidates; include only if implementation time remains', 'Optional fourth method']
]
for row, values in zip(rows[1:], entries):
    for cell, value in zip(row.cells, values):
        cell.text = value

# Update planned result matrix method labels.
t = doc.tables[5]
for row in t.rows[1:]:
    method = row.cells[2].text
    mapping = {
        'Method 2': 'NeRF Director FVS',
        'Method 3': 'Published COVER adaptation',
        'Method 4 optional': 'Progressive camera placement optional',
    }
    if method in mapping:
        row.cells[2].text = mapping[method]

# Update work-plan table with a focused method-screening step.
t = doc.tables[6]
t.rows[1].cells[1].text = 'Final method table with camera model, task, inputs, budget, baseline, reported effect, and fisheye adaptation'
t.rows[1].cells[2].text = 'Keep PCA-angle and 3D angular FPS as controls; benchmark static selector, NeRF Director FVS, and COVER adaptation; add progressive placement only if feasible'

# Replace placeholder references with verified primary references and identify the optional fourth method.
for p in doc.paragraphs:
    if p.text.startswith('Chen et al. Coverage Optimization'):
        set_para(p, 'Chen, T., Dai, A., Adang, M., Gao, G., and Schwager, M. Coverage Optimization for Camera View Selection. CVPR 2026, pp. 19443-19451.')
    elif p.text == '[TO FILL: Method 2 primary paper]':
        set_para(p, 'Xiao, W., Santa Cruz, R., Ahmedt-Aristizabal, D., Salvado, O., Fookes, C., and Lebrat, L. NeRF Director Revisiting View Selection in Neural Volume Rendering. CVPR 2024, pp. 20742-20751. DOI 10.1109/CVPR52733.2024.01960.')
    elif p.text == '[TO FILL: Method 3 primary paper]':
        set_para(p, 'Kopanas, G., and Drettakis, G. Improving NeRF Quality by Progressive Camera Placement for Free-Viewpoint Navigation. Vision Modeling and Visualization 2023. DOI 10.2312/vmv.20231222.')
    elif p.text == '[TO FILL: perspective-camera baseline papers used only for normalised comparison]':
        set_para(p, 'Perspective-camera comparisons will use each paper\'s reported matched-baseline effect, not pooled raw scores. The literature table must record camera model, dataset, view budget, baseline, and evaluation split.')

# Append a decision note as a new subsection before the references.
ref_index = next((i for i,p in enumerate(doc.paragraphs) if p.text.startswith('12 References')), None)
if ref_index is not None:
    anchor = doc.paragraphs[ref_index]._p
    from docx.oxml import OxmlElement
    newp = OxmlElement('w:p'); anchor.addprevious(newp)
    p = type(doc.paragraphs[0])(newp, doc.paragraphs[0]._parent)
    p.style = doc.styles['Heading 2']; p.add_run('Method set decision')
    newp2 = OxmlElement('w:p'); anchor.addprevious(newp2)
    p2 = type(doc.paragraphs[0])(newp2, doc.paragraphs[0]._parent)
    p2.add_run('Recommended benchmark set: PCA-angle and 3D angular FPS as controls; static visibility-and-direction selection, NeRF Director FVS, and a discrete fisheye adaptation of published COVER as the three substantive methods. Progressive camera placement remains a fourth-method option only if it can be implemented without weakening the core comparison.')

doc.save(output)
print(output)
