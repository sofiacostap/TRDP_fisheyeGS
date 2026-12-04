from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = Path(r"C:\Users\SOFIA\Documents\ChatGPT\TRDP\meeting\DirectFisheyeGS_Meeting_Brief_2026-11-15.docx")
OUT.parent.mkdir(parents=True, exist_ok=True)

NAVY = "11253F"
TEAL = "007C83"
SLATE = "5A6673"
PALE = "EAF3F5"
CREAM = "FFF6E8"
GRID = "D9E2EB"

def shade(cell, color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)

def border(cell, color=GRID):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = tc_pr.first_child_found_in("w:tcBorders")
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tc_pr.append(borders)
    for edge in ("top", "left", "bottom", "right"):
        tag = "w:" + edge
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "6")
        element.set(qn("w:color"), color)

def set_cell_margins(cell, top=90, start=110, bottom=90, end=110):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in("w:tcMar")
    if tcMar is None:
        tcMar = OxmlElement("w:tcMar")
        tcPr.append(tcMar)
    for m, v in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tcMar.find(qn("w:" + m))
        if node is None:
            node = OxmlElement("w:" + m)
            tcMar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")

def set_font(run, size=10.5, bold=False, color=NAVY):
    run.font.name = "Aptos"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Aptos")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Aptos")
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)

def add_para(doc, text="", style=None, size=10.5, bold=False, color=NAVY, space_after=7):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.12
    run = p.add_run(text)
    set_font(run, size, bold, color)
    return p

def heading(doc, text, level=1):
    p = doc.add_paragraph(style=f"Heading {level}")
    p.paragraph_format.space_before = Pt(14 if level == 1 else 9)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    set_font(run, 15 if level == 1 else 12, True, NAVY)
    return p

def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.1
    for r in p.runs:
        set_font(r, 10.5)
    run = p.add_run(text)
    set_font(run, 10.5)
    return p

def table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    for idx, label in enumerate(headers):
        c = t.rows[0].cells[idx]
        c.text = ""
        shade(c, NAVY)
        border(c)
        set_cell_margins(c)
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        r = c.paragraphs[0].add_run(label)
        set_font(r, 9.5, True, "FFFFFF")
    for row_index, row in enumerate(rows):
        cells = t.add_row().cells
        for idx, value in enumerate(row):
            c = cells[idx]
            c.text = ""
            shade(c, PALE if row_index % 2 == 0 else "FFFFFF")
            border(c)
            set_cell_margins(c)
            c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            r = c.paragraphs[0].add_run(value)
            set_font(r, 9.4)
    if widths:
        for row in t.rows:
            for idx, width in enumerate(widths):
                row.cells[idx].width = Inches(width)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.65)
section.bottom_margin = Inches(0.6)
section.left_margin = Inches(0.72)
section.right_margin = Inches(0.72)

styles = doc.styles
styles["Normal"].font.name = "Aptos"
styles["Normal"]._element.rPr.rFonts.set(qn("w:ascii"), "Aptos")
styles["Normal"]._element.rPr.rFonts.set(qn("w:hAnsi"), "Aptos")

title = doc.add_paragraph(style="Title")
title.paragraph_format.space_after = Pt(5)
title_run = title.add_run("DirectFisheye GS sparse view study")
set_font(title_run, 24, True, NAVY)

sub = doc.add_paragraph()
sub.paragraph_format.space_after = Pt(16)
sub_run = sub.add_run("Meeting brief for 15 November 2026")
set_font(sub_run, 12, False, TEAL)

add_para(doc, "Main conclusion", size=12, bold=True, color=TEAL, space_after=4)
add_para(doc, "The Flowers, Chairs, and Globe experiments form one data-efficiency study. The shared question is whether DirectFisheye GS can retain held-out novel-view quality when only a small number of fisheye photographs are available, and whether a geometry-aware choice of those photographs is better than simple geometric sampling.", size=11, space_after=12)

heading(doc, "1  Unified research question")
add_para(doc, "Primary question: Given a fixed sparse training budget and a shared full-scene COLMAP reconstruction, does geometry-aware photo selection based on COLMAP visibility and viewing direction improve DirectFisheye GS reconstruction compared with simple pose-based or uniform sampling?", size=11)
add_para(doc, "This question is deliberately narrow. It holds the reconstruction pipeline fixed and asks whether the input subset can be chosen more intelligently. The current work studies sparse images with shared geometry; it does not yet claim an end-to-end sparse capture pipeline.", size=10.5, color=SLATE)

heading(doc, "2  Why the completed Chairs and Globe experiments were necessary")
add_para(doc, "Yes, the completed experiments were necessary. They establish the operating range in which a selection method can be evaluated fairly. Without them, a later improvement from a proposed selector would have no meaningful baseline or budget rationale.", size=11)
table(doc,
      ["Completed evidence", "Why it matters for the joint study"],
      [
          ["Full-view baselines on Chairs and Globe", "Verify that the environment, conversion, CVO configuration, and held-out evaluation work before reducing inputs."],
          ["12, 24, 48, and 96 uniformly distributed training views", "Calibrate the quality loss caused by image scarcity and identify useful sparse budgets."],
          ["24 views at 360°, 180°, and 90° coverage", "Show that view count alone is insufficient. The distribution of the same number of photos changes reconstruction quality."],
          ["Fixed test sets and fixed CVO recipe", "Make later subset-selection comparisons attributable to the selected images rather than to a changed pipeline."],
      ],
      [2.2, 4.7])
add_para(doc, "The practical consequence is that 12 and 24 views are meaningful evaluation budgets. Twelve views is a difficult regime. Twenty-four views gives usable reconstructions in both scenes while leaving room for a better subset to improve results.", size=10.5, color=SLATE)

heading(doc, "3  What the Flowers experiments contribute")
add_para(doc, "The Flowers work moves from describing the sparse-view problem to proposing a way to solve part of it. It tests static photo selection before training, using information already stored in the shared COLMAP reconstruction.", size=11)
table(doc,
      ["Flowers setup", "What it tests"],
      [
          ["149 original fisheye photographs", "A single FisheyeNeRF scene."],
          ["130 training candidates and 19 fixed test images", "The same held-out images support fair comparison across selectors."],
          ["10 and 20 selected training views", "Two sparse budgets: one very constrained and one less constrained."],
          ["XY angle spacing and 3D angular FPS", "Pose-only selection baselines."],
          ["Coverage selection using COLMAP points and camera directions", "A geometry-aware selector that values new visible points and useful additional viewing directions."],
      ],
      [2.5, 4.4])
add_para(doc, "Why 10 and 20 views? The report does not present them as universal quality thresholds. They are two deliberately sparse budgets that make it possible to see whether a selector helps when the input set is small. The useful lesson for our joint work is the experimental structure, not the exact numbers.", size=10.5, color=SLATE)
add_para(doc, "Flowers result: the coverage selector modestly outperformed the angle-only alternatives at the same budget. At 10 views, it reached 16.538 test PSNR, compared with 16.093 for the XY-angle baseline and 15.330 for angular FPS. At 20 views, coverage reached 18.515 versus 18.269 for angular FPS. Each condition currently has one run, so the result is promising rather than final.", size=10.5, color=NAVY)

heading(doc, "4  How the two workstreams complement each other")
table(doc,
      ["Flowers contribution", "Chairs and Globe contribution", "Joint value"],
      [
          ["Proposes a static geometry-aware selector.", "Establishes full-view and sparse-view references on two additional scenes.", "Tests whether a selection method generalises beyond one scene."],
          ["Compares selection mechanisms at 10 and 20 views.", "Shows the effects of count and angular distribution at 12, 24, 48, and 96 views.", "Selects meaningful budgets and controls for the difficulty of the sparse regime."],
          ["Uses COLMAP visibility and viewing directions.", "Shows that broad versus sector-limited camera coverage changes quality even at the same count.", "Tests whether scene-aware selection can outperform simple distribution rules."],
      ],
      [2.15, 2.3, 2.45])
add_para(doc, "The correct framing is not that one person ran the main project and the other ran preliminary work. The work is sequential: Sofia establishes the evaluation envelope and cross-scene baselines; the Flowers work supplies a concrete selection hypothesis; the next runs test that hypothesis on the calibrated Chairs and Globe budgets.", size=10.8, bold=True, color=NAVY)

heading(doc, "5  The next experiment")
add_para(doc, "Primary experiment: transfer the Flowers coverage selector to Chairs and Globe while keeping the existing protocol fixed.", size=11, bold=True)
table(doc,
      ["Condition", "Training subset", "Runs already available", "New work"],
      [
          ["Budget 24, uniform", "24 broadly distributed images", "Chairs and Globe", "None."],
          ["Budget 24, coverage selector", "24 images selected from full-scene COLMAP observations and directions", "None", "Train Chairs and Globe."],
          ["Budget 12, uniform", "12 broadly distributed images", "Chairs and Globe", "None."],
          ["Budget 12, coverage selector", "12 images selected by the same method", "None", "Train Chairs and Globe after the 24-view comparison."],
      ],
      [1.35, 2.45, 1.45, 1.65])
add_para(doc, "Keep fixed: native fisheye images, full-scene COLMAP reconstruction, test manifests, DirectFisheye GS source version, CVO reciprocal preset, batch size 2, 30,000 iterations, resolution behaviour, and PSNR, SSIM, LPIPS evaluation. The selector may use only the original training candidates and must exclude all test-image observations.", size=10.5)
add_para(doc, "Optional direct comparison: reproduce the partner's 3D angular FPS baseline at 24 views on Chairs and Globe. This adds two runs and makes the cross-scene comparison more exact. It is useful, but not required before evaluating the coverage selector against the already completed uniform baseline.", size=10.5, color=SLATE)

heading(doc, "6  Run plan and decision points")
table(doc,
      ["Step", "Action", "Reason"],
      [
          ["1", "Freeze the exact selector code, its input files, tie-breaking rule, and generated manifests.", "A selection experiment is reproducible only if the selected image lists are saved."],
          ["2", "Validate the selector on Flowers from the saved report before transferring it.", "Confirm that the shared implementation reproduces the reported image lists and metrics."],
          ["3", "Generate 24-view Chairs and Globe manifests, excluding test images from every selector calculation.", "Creates two directly comparable conditions against the completed uniform 24-view runs."],
          ["4", "Train both 24-view coverage-selected subsets with the fixed CVO recipe and evaluate the fixed test sets.", "Tests the main cross-scene generalisation question."],
          ["5", "If the 24-view result is consistent, repeat at 12 views and repeat the strongest contrast with a second seed.", "Tests whether the effect survives a harder budget and training randomness."],
          ["6", "Only after this, consider sparse-only COLMAP as an end-to-end realism extension.", "Separates the selection question from the separate question of sparse geometric calibration."],
      ],
      [0.45, 3.45, 3.0])

heading(doc, "7  What to say in the meeting")
add_para(doc, "We first validated DirectFisheye GS and mapped the sparse-view regime on Chairs and Globe. Those runs show that both the number of images and their spatial distribution affect held-out quality, so image count alone is not a fair definition of a sparse capture. In parallel, the Flowers work proposes a static selector that uses COLMAP visibility and viewing direction rather than only camera pose. The next joint step is to test whether that selector improves over uniform sampling at the same 12- and 24-view budgets on Chairs and Globe. This turns the project from an observation about fewer images into a controlled test of a geometry-aware acquisition policy.", size=11)

heading(doc, "8  Questions to put to the supervisors")
bullet(doc, "Should the main claim focus on cross-scene evaluation of the geometry-aware selector under shared full-scene COLMAP geometry?")
bullet(doc, "Do they prefer 24 views as the first primary budget, with 12 views as the harder follow-up condition?")
bullet(doc, "Should we include the 3D angular FPS baseline on Chairs and Globe, or is uniform sampling sufficient as the primary comparator?")
bullet(doc, "After the selection study, is sparse-only COLMAP worth adding as a separate end-to-end realism extension?")

heading(doc, "9  Important limitation to state honestly")
add_para(doc, "All completed sparse-view experiments use a COLMAP reconstruction built from every image in the scene. Test images are excluded from Gaussian-Splatting optimisation and from subset selection, but the full reconstruction has already used them to estimate camera geometry. Therefore the present study answers a sparse-training-image question, not yet a fully sparse capture question. This is a controlled design choice, not a flaw, because it isolates subset selection before introducing the separate difficulty of sparse calibration.", size=10.5, color=SLATE)

add_para(doc, "Sources used in this brief: Flowers Final Experiment Report Updated; completed Chairs and Globe experiment records and meeting presentation.", size=8.5, color=SLATE, space_after=0)

for section in doc.sections:
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("TRDP DirectFisheye GS  |  Meeting brief  |  15 November 2026")
    set_font(r, 8, False, SLATE)

doc.save(OUT)
print(OUT)
