from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = r'C:\Users\SOFIA\Documents\ChatGPT\TRDP\Fisheye_View_Selection_Final_Report_Draft_v4.docx'
N='17365D'; T='1E8C7A'; P='EEF4F8'; G='D9D9D9'; Y='FFF2CC'

def shade(c, fill):
    tcPr=c._tc.get_or_add_tcPr(); e=OxmlElement('w:shd'); e.set(qn('w:fill'),fill); tcPr.append(e)
def border(c):
    tcPr=c._tc.get_or_add_tcPr(); b=tcPr.first_child_found_in('w:tcBorders')
    if b is None: b=OxmlElement('w:tcBorders'); tcPr.append(b)
    for edge in ('top','left','bottom','right'):
        x=OxmlElement('w:'+edge); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),G); b.append(x)
def headerrow(row):
    p=row._tr.get_or_add_trPr(); e=OxmlElement('w:tblHeader'); e.set(qn('w:val'),'true'); p.append(e)
def h(doc,text,lvl=1):
    p=doc.add_heading(text,lvl); p.paragraph_format.keep_with_next=True; return p
def body(doc,text):
    p=doc.add_paragraph(text); p.paragraph_format.space_after=Pt(7); p.paragraph_format.line_spacing=1.1; return p
def bullets(doc,items):
    for x in items:
        p=doc.add_paragraph(x,style='List Bullet'); p.paragraph_format.space_after=Pt(2)
def table(doc, heads, rows, widths=None, fs=8.5):
    tb=doc.add_table(rows=1,cols=len(heads)); tb.style='Table Grid'; tb.alignment=WD_TABLE_ALIGNMENT.CENTER; tb.autofit=False
    headerrow(tb.rows[0])
    for i,v in enumerate(heads):
        c=tb.rows[0].cells[i]; c.text=v; shade(c,N); border(c); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        if widths: c.width=Inches(widths[i])
        for p in c.paragraphs:
            p.alignment=WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs: r.font.bold=True; r.font.color.rgb=RGBColor(255,255,255); r.font.size=Pt(fs)
    for ri,row in enumerate(rows):
        cs=tb.add_row().cells
        for i,v in enumerate(row):
            c=cs[i]; c.text=str(v); border(c); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            if widths: c.width=Inches(widths[i])
            if str(v).startswith('TBD') or str(v).startswith('Not run'): shade(c,Y)
            elif ri%2: shade(c,P)
            for p in c.paragraphs:
                p.paragraph_format.space_after=Pt(1); p.paragraph_format.space_before=Pt(1)
                p.alignment=WD_ALIGN_PARAGRAPH.CENTER if i>=2 else WD_ALIGN_PARAGRAPH.LEFT
                for r in p.runs: r.font.size=Pt(fs)
    doc.add_paragraph()
    return tb

doc=Document(); s=doc.sections[0]; s.top_margin=Inches(.72); s.bottom_margin=Inches(.65); s.left_margin=Inches(.75); s.right_margin=Inches(.75)
for name,size in [('Normal',10.5),('Title',26),('Subtitle',13),('Heading 1',16),('Heading 2',12.5),('Heading 3',11)]:
    st=doc.styles[name]; st.font.name='Aptos'; st._element.rPr.rFonts.set(qn('w:eastAsia'),'Aptos'); st.font.size=Pt(size); st.font.color.rgb=RGBColor(0,0,0)
title=doc.add_paragraph(style='Title'); title.add_run('View Selection Methods for Native Fisheye Gaussian Splatting')
sub=doc.add_paragraph('Final report draft',style='Subtitle'); sub.paragraph_format.space_after=Pt(24)
body(doc,'TRDP project | Work in progress | This draft fixes the research question, literature framing, experimental design, and result schema. Results and the final interpretation will be completed after the remaining experiments.')

h(doc,'Abstract')
body(doc,'View selection methods for neural rendering and Gaussian Splatting have mostly been designed and evaluated for regular perspective cameras. Their assumptions about camera separation, visual overlap, and geometric coverage may not transfer directly to native fisheye imagery, where projection distortion and a wide field of view change how images observe a scene. This work evaluates three selection principles under native fisheye DirectFisheye-GS: 3D angular farthest-point sampling, NeRF Director Farthest View Sampling, and a static COVER-inspired visibility-and-direction selector. Each is compared with repeated Random Selection at matched training-view budgets on Flowers, Chairs, and Globe using fixed held-out test views and a shared protocol. The study reports held-out novel-view PSNR, SSIM, and LPIPS, method-minus-Random effects, and qualitative held-out renderings. The objective is to identify whether these principles transfer to fisheye, which require adaptation, and why their behaviour differs from regular-camera evidence.')

h(doc,'1 Introduction')
body(doc,'Three-dimensional Gaussian Splatting reconstructs a scene from posed images and represents it with optimised 3D Gaussian primitives. Recent work has extended this paradigm to native fisheye images, avoiding undistortion and preserving their wide field of view. However, native fisheye projection changes the relation between camera motion, overlap, peripheral distortion, and image evidence. As a result, view-selection methods validated on perspective-camera data cannot be assumed to work unchanged.')
body(doc,'The motivation for this project comes from earlier TRDP work in which regular-camera assumptions did not always transfer cleanly to fisheye Gaussian Splatting. The present study therefore does not claim that a reduced training subset eliminates the need for a complete capture or a reliable COLMAP reconstruction. Instead, it tests the transferability of view-selection methods under a controlled native-fisheye DirectFisheye-GS protocol.')

h(doc,'2 Research question and contributions')
h(doc,'2.1 Research question',2)
body(doc,'At matched sparse training-view budgets, do 3D angular farthest-point sampling, NeRF Director Farthest View Sampling, and a static COVER-inspired selector improve held-out novel-view quality over Random Selection for native fisheye DirectFisheye-GS scenes, and how do their gains and failure modes relate to regular perspective-camera evidence?')
h(doc,'2.2 Contributions',2)
bullets(doc,[
'A literature-aligned native-fisheye benchmark in which both smart methods are compared with repeated Random Selection under a fixed DirectFisheye-GS protocol.',
'A comparison of a spatial-only 3D angular FPS control, overlap-aware Farthest View Sampling, and a static coverage-inspired selector at four matched training-view budgets.',
'A cross-scene analysis of whether each selection principle transfers to fisheye, fails, or requires a stated adaptation.',
'A numerical literature comparison based on each method’s effect relative to Random Selection, without pooling raw scores across datasets.'
])

h(doc,'3 Background and related work')
h(doc,'3.1 Native fisheye Gaussian Splatting',2)
body(doc,'DirectFisheye-GS integrates a fisheye camera model directly into Gaussian Splatting and introduces cross-view joint optimisation to address inconsistencies that can arise near fisheye image boundaries. It provides the native-fisheye reconstruction backbone used in this study. Its cross-view optimisation is a training strategy; it is not a method for choosing the training-image subset.')
h(doc,'3.2 Why perspective view selection may not transfer',2)
body(doc,'Perspective methods commonly use camera-centre distance, angular separation, overlap, uncertainty, or geometric coverage as proxies for useful image diversity. Fisheye cameras preserve a much wider visual field but exhibit non-linear projection and stronger peripheral distortion. A distance or overlap score that worked for a perspective trajectory may therefore overestimate, underestimate, or mischaracterise useful visual diversity in fisheye data. This study tests that transfer empirically rather than assuming either success or failure.')
h(doc,'3.3 Selected methods from regular-camera literature',2)
table(doc,['Method','Original setting and evidence','Principle','Fisheye study role'],[
['NeRF Director FVS','Xiao et al., CVPR 2024; regular-camera NeRF Synthetic and Tanks and Temples experiments','Greedy farthest-view sampling using camera separation plus SfM photogrammetric distance from shared feature tracks','Published fixed-subset method adapted to native fisheye candidates'],
['COVER','Chen et al., CVPR 2026; fixed-dataset and embodied perspective-camera view selection','Sequentially favour candidates that cover geometry insufficiently observed by selected cameras; derived from a tractable Fisher-information approximation','Source of the coverage principle only; it is not a separate method in this benchmark'],
['Static COVER-inspired selector','Custom static fisheye method informed by the coverage principle in COVER','Select a complete subset before GS training using frozen COLMAP point observations and point-to-camera direction diversity','Project method; not claimed as a reproduction or numerical replication of published COVER'],
['3D angular FPS','Spatial-only farthest-view variants are analysed in NeRF Director and generic FPS is widely used for camera diversity','Greedily choose the candidate camera direction with maximal minimum angular distance from selected directions','Perspective analogue of the spatial-only FVS ablation; a control without SfM overlap information'],
['Random Selection','Shared standard baseline in both NeRF Director and COVER evaluations','Select the specified number of training views uniformly at random from the eligible candidate pool','Three fixed random manifests per scene and budget establish a mean and spread for the fisheye baseline']
],[1.6,3.0,2.75,2.6],8.1)
body(doc,'NeRF Director reported that fixed-subset FVS can improve over Random Selection on regular-camera datasets. It also analyses spatial-only farthest-view variants, making 3D angular FPS a useful fisheye control for the value of geometry-only camera spread before shared-SfM overlap is added. COVER provides the conceptual origin for the static selector, but its published method is sequential and active whereas the benchmark selector is a fixed pre-training subset rule. The study therefore tests transfer of the coverage principle, not numerical reproduction of published COVER. Random Selection is retained because it is the shared baseline used in the source papers and provides the literature-facing reference for all fisheye comparisons.')
h(doc,'3.4 Fair comparison with perspective-camera literature',2)
body(doc,'The comparison unit is each method’s effect over Random Selection. Within a fisheye scene and budget, the PSNR effect is the method PSNR minus the mean PSNR of the three matched random manifests. For SSIM and LPIPS, analogous signed metric differences are reported. This matches the comparison logic used in the FVS and COVER literature. Raw scores across papers will not be averaged, ranked, or subtracted because datasets, scenes, resolutions, view budgets, test splits, backbones, and training schedules differ. Instead, the report will place each paper’s method-versus-Random effect beside the corresponding fisheye effect and interpret the direction and practical magnitude cautiously.')

h(doc,'4 Experimental design')
h(doc,'4.1 Scenes and fixed test protocol',2)
table(doc,['Scene','Full COLMAP images','Training candidates','Held-out test images','Status'],[
['Flowers','149','130','19','Partner reference scene'],['Chairs','219','191','28','Project scene'],['Globe','216','189','27','Project scene']
],[1.25,1.55,1.5,1.6,4.0],9)
body(doc,'For the current benchmark, full-scene COLMAP geometry is frozen once per scene. All test RGB images are excluded from GS optimisation and all test observation tracks are excluded from methods that use COLMAP visibility. The frozen COLMAP model was nevertheless built from the full image collection, including later test images. This isolates the training-view-selection question but makes the geometry test-assisted; the study must not be presented as an end-to-end sparse-capture result.')
h(doc,'4.2 Shared evaluation and training configuration',2)
table(doc,['Component','Fixed configuration'],[
['Image model','Native fisheye images; no undistortion'],
['Geometry','Frozen full-scene COLMAP cameras, poses, and sparse point cloud'],
['Training backbone','DirectFisheye-GS'],
['Training iterations','30,000'],
['Batch size','2'],
['Cross-view optimisation','CVO reciprocal preset'],
['Evaluation','Fixed held-out test cameras; render every test view'],
['Primary metrics','Mean PSNR, mean SSIM, and mean LPIPS over all held-out test images'],
['Budgets','12, 24, 48, and 96 selected training views'],
['Random baseline','Three frozen random manifests per scene and budget; selector seed recorded'],
['Reproducibility','Frozen manifest, image ordering, geometry identity, command, training seed, selector seed, and result JSON recorded for every run']
],[2.5,7.4],9)
h(doc,'4.3 Methods and fisheye adaptations',2)
table(doc,['Method','Selection inputs','Procedure','Fisheye adaptation and limitation'],[
['Static COVER-inspired selector','Frozen COLMAP points, candidate observation tracks, and point-to-camera directions','Greedily select a complete pre-training subset with high marginal point visibility and direction representation','Static project method inspired by COVER. Test tracks are excluded. It uses full frozen geometry and is not a reproduction of published COVER'],
['NeRF Director FVS','Camera centres and pairwise shared COLMAP point IDs','Use the paper\'s greedy farthest-view rule with combined spatial and photogrammetric distance','Replace regular-camera SfM tracks with frozen fisheye COLMAP tracks; freeze alpha, initial views, normalisation, and tie-breaking before runs'],
['3D angular FPS','Camera directions from one frozen scene reference point','Greedily select the candidate with the largest minimum angular distance to selected cameras','Spatial-only analogue of FVS. Freeze scene reference, initial view, angular metric, image ordering, and tie-breaking before runs'],
['Random Selection','Eligible training-view image names','Uniformly sample a complete subset without replacement','Generate and freeze three manifests per scene and budget before training; never sample from held-out test images']
],[1.45,2.15,3.15,3.15],7.7)
h(doc,'4.4 Experimental matrix and seed policy',2)
body(doc,'The primary matrix contains 3 scenes and 4 budgets. For every scene-budget pair, it runs one 3D angular-FPS manifest, one FVS manifest, one static COVER-inspired manifest, and three independently sampled Random manifests, giving 72 runs. The three random manifests measure selection variability; they are not training-seed repeats. After the primary matrix, a confirmation stage repeats selected central comparisons with identical manifests and a new training seed, changing only training randomness.')

h(doc,'5 Evaluation and analysis plan')
h(doc,'5.1 Fisheye quantitative evaluation',2)
body(doc,'Each run is evaluated by rendering every held-out test camera and comparing the render with the corresponding real RGB test image. PSNR, SSIM, and LPIPS are first averaged over the entire held-out test set. For each scene and budget, the three Random runs produce a mean and standard deviation. The direct effects are 3D angular FPS minus mean Random, FVS minus mean Random, and static COVER-inspired minus mean Random. These are the comparisons from which the report will claim that a method improves or worsens Random Selection under the fisheye protocol. Per-view values are retained for distribution plots and diagnostics, but one selected test image never replaces the aggregate test-set result.')
table(doc,['Quantity','Definition','Interpretation'],[
['Global PSNR, SSIM, LPIPS','Mean across all held-out test renders','Primary reconstruction-quality result for a run'],
['Random-relative effect','Method metric minus mean of three Random manifests at same scene and budget','Primary direct and literature-aligned comparison'],
['Random selection variation','Mean and spread across three independently selected Random manifests','Stability of the Random baseline'],
['Training-seed variation','Mean and spread across repeated training seeds where available','Stability of a claimed gain after primary screening'],
['Per-view metric distribution','Metric for each held-out test camera','Shows whether a global gain is widespread or concentrated in certain viewpoints'],
['Full-reference gap recovery','Optional normalisation against matched full-view reference','Describes progress toward the full-view condition within a scene only']
],[2.2,3.5,4.2],8.5)
h(doc,'5.2 Perspective literature comparison',2)
body(doc,'The report will also include numbers from the regular-camera papers. They answer a different question: what effect did the authors report for their selector over Random Selection in their own perspective-camera protocol? The table records the paper value and baseline exactly as reported, then places it beside the fisheye effect over mean Random. This is the strongest available numerical connection without rerunning perspective scenes. It is not a valid subtraction or percentage comparison because scene content, resolution, view budgets, backbone, and training schedule may differ. For the static COVER-inspired selector, the comparison concerns transfer of the coverage principle rather than direct replication of published COVER.')
table(doc,['Method','Regular-camera evidence to report','Fisheye evidence to report','Permitted conclusion'],[
['3D angular FPS','Spatial-only FVS ablation and its Random comparison where reported in NeRF Director','PSNR, SSIM, LPIPS and FPS-minus-mean-Random effect for every scene and budget','Whether spatially distributed camera directions retain an advantage over Random under native-fisheye input'],
['NeRF Director FVS','Paper metric, view budget, reported FVS-minus-Random effect, and exact Random protocol','PSNR, SSIM, LPIPS and FVS-minus-mean-Random effect for every scene and budget','Whether FVS retains an advantage over Random under native-fisheye input, with protocol differences stated'],
['Static COVER-inspired selector','Published COVER-minus-Random result, coverage principle, and active perspective setting','PSNR, SSIM, LPIPS and selector-minus-mean-Random effect for every scene and budget','Whether the coverage principle remains useful after a static fisheye adaptation; not whether the result numerically replicates COVER']
],[1.6,3.0,3.0,2.6],8.0)
h(doc,'5.3 Qualitative and mechanism-based analysis',2)
body(doc,'This section will contain: selected-camera layouts; overlap, point-coverage, or direction-diversity summaries; matched held-out renders; and spatial error maps. It will relate observed failures or gains to the information used by each method, such as whether a pose-only score misses visibility diversity or whether a coverage score is sensitive to fisheye projection and peripheral regions. It will report evidence from the completed runs rather than state conclusions in advance.')

h(doc,'6 Results')
body(doc,'This section is intentionally structured for direct completion once runs finish. The main report will present compact tables and plots; the complete condition-by-condition table will remain in Appendix A.')
h(doc,'6.1 Main results summary table',2)
table(doc,['Scene','Views','Random PSNR mean SD','FPS minus Random','FVS minus Random','Static COVER inspired minus Random','Status'],[
*[ [scene,str(budget),'TBD','TBD','TBD','TBD','Planned'] for scene in ['Flowers','Chairs','Globe'] for budget in [12,24,48,96] ]
],[.75,.55,1.55,1.25,1.25,2.2,1.55],7.5)
h(doc,'6.2 Interpretation to be completed after experiments',2)
body(doc,'The final discussion will answer: Which method performs best at each budget? Does a method transfer consistently across Flowers, Chairs, and Globe? Does its behaviour differ from regular-camera reports? Which fisheye-specific geometric or projection issue plausibly explains the observed pattern? The answer will be based on aggregate metrics, repeated seeds where available, selected-view statistics, and qualitative evidence.')

h(doc,'7 Limitations and scope')
bullets(doc,[
'The frozen full-scene COLMAP reconstruction contains test-assisted geometry. The study evaluates selection given reliable geometry, not end-to-end sparse capture.',
'The static selector is inspired by the coverage principle in COVER but is not the published sequential COVER method; cross-paper comparison therefore concerns the coverage principle, not direct numerical replication.',
'The scenes are limited to Flowers, Chairs, and Globe. Cross-scene consistency is informative but does not establish universal behaviour.',
'Relative effects can contextualise regular-camera literature, but differences in datasets and protocols prevent raw-score averaging.',
'A limited seed count constrains statistical confidence; confirmation runs should focus on the central claims.'
])

h(doc,'8 Work plan')
table(doc,['Task','Output','Status'],[
['Freeze FVS implementation','Manifest generator with spatial normalisation, photogrammetric term weight, initial subset, and deterministic tie-breaking','To do'],
['Freeze static selector','Written score, candidate filtering, tie-breaking, and manifest version for the COVER-inspired method','To do'],
['Create random baseline','Three random manifests per scene and budget with recorded selector seeds','To do'],
['Run primary matrix','Results for 3 scenes x 4 budgets x 6 manifests: angular FPS, FVS, static COVER-inspired, and three Random','To do'],
['Run confirmation seeds','New training-seed repeat of selected central comparisons with unchanged manifests','Decision pending'],
['Generate analysis assets','Aggregate tables, baseline-relative plots, selected-camera plots, renders, error maps','After runs'],
['Complete literature comparison','Perspective and fisheye method table with matched-baseline effects','In progress']
],[2.7,5.4,2.0],8.5)

h(doc,'9 Conclusion')
body(doc,'This report evaluates whether view-selection methods developed principally for perspective-camera radiance fields transfer to native fisheye Gaussian Splatting. The experiment controls the DirectFisheye-GS backbone and held-out evaluation while varying the training-view selector. Its contribution is not a claim that fewer images remove the need for COLMAP; it is a systematic account of which selection principles remain effective under fisheye projection, which do not, and what adaptation is required.')

h(doc,'References')
refs=[
'[1] Kerbl, B., Kopanas, G., Leimkuehler, T., and Drettakis, G. 3D Gaussian Splatting for Real-Time Radiance Field Rendering. ACM Transactions on Graphics, 42(4), 2023.',
'[2] Yang, Z., Xie, F., Xue, X., Zhang, R., Huang, T., Liu, Y., Ji, M., and Yu, T. DirectFisheye-GS Enabling Native Fisheye Input in Gaussian Splatting with Cross-View Joint Optimization. CVPR, 2026, pp. 4942-4952.',
'[3] Xiao, W., Santa Cruz, R., Ahmedt-Aristizabal, D., Salvado, O., Fookes, C., and Lebrat, L. NeRF Director Revisiting View Selection in Neural Volume Rendering. CVPR, 2024, pp. 20742-20751. DOI 10.1109/CVPR52733.2024.01960.',
'[4] Chen, T., Dai, A., Adang, M., Gao, G., and Schwager, M. Coverage Optimization for Camera View Selection. CVPR, 2026, pp. 19443-19451.',
'[5] Gunes, U., Turkulainen, M., Silaev, M., Kannala, J., and Rahtu, E. 3D Gaussian Splatting with Fisheye Images Field of View Analysis and Depth-Based Initialization. VISAPP, Volume 3, pp. 229-236, 2026.'
]
for r in refs: body(doc,r)

doc.add_page_break(); h(doc,'Appendix A Complete result matrix')
body(doc,'Fill this table after every run. “Planned” denotes a required condition that has not yet been executed; it does not mean a failed run. The three Random rows use distinct selector seeds but the same training seed during the primary matrix.')
methods=['Random Selection','3D angular FPS','NeRF Director FVS','Static COVER-inspired selector']
known={}
rows=[]
for scene in ['Flowers','Chairs','Globe']:
 for budget in [12,24,48,96]:
  for method, selector_seed in [('Random Selection','0'),('Random Selection','1'),('Random Selection','2'),('3D angular FPS','fixed'),('NeRF Director FVS','fixed'),('Static COVER-inspired selector','fixed')]:
   rows.append([scene,budget,method,'0',selector_seed,'TBD','TBD','TBD','Planned'])
table(doc,['Scene','Views','Method','Training seed','Selector seed','PSNR','SSIM','LPIPS','Status'],rows,[.65,.5,1.9,.75,.75,.65,.65,.65,1.0],7.0)

doc.save(OUT); print(OUT)
