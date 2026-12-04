from __future__ import annotations

import csv
import json
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / ".doc_report_work" / "meeting_export_raw"
OUT = ROOT / "meeting" / "selection-study-results-2026-11-22"
EVIDENCE = OUT / "evidence"
ASSETS = OUT / "figures"

SCENES = ["chairs", "globe"]
METHODS = ["pca_angle", "angular_fps", "coverage"]
VIEWS = [12, 24]
DISPLAY = {
    "pca_angle": "PCA angle",
    "angular_fps": "3D angular FPS",
    "coverage": "Static coverage",
}
COLORS = {
    "pca_angle": "#365E8D",
    "angular_fps": "#BD7A3A",
    "coverage": "#1E8C7A",
}
NAVY = "17365D"
PALE = "EEF4F8"
GRID = "D9E2F3"


def run_id(scene: str, method: str, views: int) -> str:
    return f"{scene}_{method}_{views}views_cvo_recip_seed0_v1"


def rgb(hex_color: str) -> tuple[int, int, int]:
    value = hex_color.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def load_metrics() -> dict:
    metrics = {}
    for scene in SCENES:
        metrics[scene] = {}
        for views in VIEWS:
            metrics[scene][views] = {}
            for method in METHODS:
                path = RAW / "results" / "selection-study" / run_id(scene, method, views) / "results_test.json"
                data = json.loads(path.read_text())['ours_30000']
                metrics[scene][views][method] = {
                    "PSNR": float(data["PSNR"]),
                    "SSIM": float(data["SSIM"]),
                    "LPIPS": float(data["LPIPS"]),
                }
    return metrics


def prepare_export(metrics: dict) -> None:
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    ASSETS.mkdir(parents=True, exist_ok=True)
    for scene in SCENES:
        for views in VIEWS:
            for method in METHODS:
                src = RAW / "results" / "selection-study" / run_id(scene, method, views)
                dst = EVIDENCE / run_id(scene, method, views)
                dst.mkdir(parents=True, exist_ok=True)
                for name in ["results_test.json", "per_view_test.json", "cfg_args"]:
                    shutil.copy2(src / name, dst / name)
                render = src / "test" / "ours_30000" / "renders" / "00000.png"
                shutil.copy2(render, dst / "test_render_00000.png")
    for scene in SCENES:
        gt_src = RAW / "results" / "selection-study" / run_id(scene, "pca_angle", 12) / "test" / "ours_30000" / "gt" / "00000.png"
        shutil.copy2(gt_src, EVIDENCE / f"{scene}_test_gt_00000.png")
    manifests_src = RAW / "manifests" / "selection-study"
    manifests_dst = EVIDENCE / "manifests"
    if manifests_dst.exists():
        shutil.rmtree(manifests_dst)
    shutil.copytree(manifests_src, manifests_dst)

    with (OUT / "seed0_results_summary.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["scene", "views", "method", "psnr", "ssim", "lpips", "psnr_delta_vs_pca"])
        for scene in SCENES:
            for views in VIEWS:
                pca = metrics[scene][views]["pca_angle"]["PSNR"]
                for method in METHODS:
                    m = metrics[scene][views][method]
                    w.writerow([scene, views, method, f"{m['PSNR']:.7f}", f"{m['SSIM']:.7f}", f"{m['LPIPS']:.7f}", f"{m['PSNR'] - pca:+.7f}"])

    readme = OUT / "README_meeting_package.txt"
    readme.write_text(
        "DirectFisheye GS sparse view selection study meeting package\n\n"
        "Contents\n"
        "- DirectFisheyeGS_Selection_Study_Report_2026-11-22.docx: meeting report\n"
        "- seed0_results_summary.csv: all twelve final mean test metrics\n"
        "- figures: PSNR plot and matched held out visual comparisons\n"
        "- evidence: copied metric files, per view scores, selected renders, and frozen manifests\n\n"
        "Scope\n"
        "The package covers the completed seed 0 core matrix: Chairs and Globe, 12 and 24 training views, and PCA angle, 3D angular FPS, and static coverage selection.\n"
        "The static coverage selector is a custom COLMAP based adaptation inspired by COVER; it is not the published COVER algorithm.\n"
        "All comparisons share frozen test views and full scene COLMAP geometry. Geometry contains test assisted reconstruction information; test RGB and test observation tracks were excluded from selection and training.\n",
        encoding="utf-8",
    )


def draw_psnr_plot(metrics: dict, output: Path) -> None:
    canvas = Image.new("RGB", (1600, 620), "white")
    draw = ImageDraw.Draw(canvas)
    title = font(34, True)
    label = font(22)
    tick = font(18)
    draw.text((45, 28), "Held out test PSNR by training view budget", font=title, fill=rgb("#132B4C"))
    for idx, scene in enumerate(SCENES):
        left = 80 + idx * 785
        top, width, height = 115, 650, 410
        psnrs = [metrics[scene][view][method]["PSNR"] for view in VIEWS for method in METHODS]
        ymin = min(psnrs) - 0.35
        ymax = max(psnrs) + 0.35
        draw.text((left, 78), scene.capitalize(), font=font(26, True), fill=rgb("#132B4C"))
        for step in range(5):
            yv = ymin + (ymax - ymin) * step / 4
            y = top + height - (yv - ymin) / (ymax - ymin) * height
            draw.line((left, y, left + width, y), fill=rgb("#D9E2F3"), width=2)
            draw.text((left - 58, y - 10), f"{yv:.1f}", font=tick, fill=rgb("#4B5C70"))
        draw.line((left, top, left, top + height), fill=rgb("#203B5B"), width=3)
        draw.line((left, top + height, left + width, top + height), fill=rgb("#203B5B"), width=3)
        xs = [left + 120, left + width - 120]
        for x, view in zip(xs, VIEWS):
            draw.text((x - 18, top + height + 15), str(view), font=label, fill=rgb("#203B5B"))
        draw.text((left + 220, top + height + 54), "training views", font=label, fill=rgb("#4B5C70"))
        for mi, method in enumerate(METHODS):
            points = []
            for x, view in zip(xs, VIEWS):
                value = metrics[scene][view][method]["PSNR"]
                y = top + height - (value - ymin) / (ymax - ymin) * height
                points.append((x, y))
            draw.line(points, fill=rgb(COLORS[method]), width=5)
            for x, y in points:
                draw.ellipse((x - 8, y - 8, x + 8, y + 8), fill=rgb(COLORS[method]))
                draw.text((x - 29, y - 35), f"{metrics[scene][VIEWS[points.index((x,y))]][method]['PSNR']:.2f}", font=tick, fill=rgb(COLORS[method]))
        legend_x = left + 90
        for mi, method in enumerate(METHODS):
            x = legend_x + mi * 175
            draw.line((x, 570, x + 26, 570), fill=rgb(COLORS[method]), width=5)
            draw.text((x + 34, 556), DISPLAY[method], font=tick, fill=rgb("#203B5B"))
    canvas.save(output)


def add_label(draw: ImageDraw.ImageDraw, box, label: str, subtitle: str = "") -> None:
    x0, y0, x1, _ = box
    draw.rectangle((x0, y0, x1, y0 + 56), fill=rgb("#17365D"))
    draw.text((x0 + 12, y0 + 8), label, font=font(23, True), fill="white")
    if subtitle:
        draw.text((x0 + 12, y0 + 32), subtitle, font=font(16), fill=rgb("#DCEAF4"))


def draw_contact_sheet(scene: str, metrics: dict, output: Path) -> None:
    thumb_w, thumb_h = 330, 186
    margin, gap = 35, 18
    canvas = Image.new("RGB", (4 * thumb_w + 2 * margin + 3 * gap, 2 * (thumb_h + 70) + 160), "white")
    draw = ImageDraw.Draw(canvas)
    draw.text((margin, 22), f"{scene.capitalize()} matched held out reconstruction", font=font(32, True), fill=rgb("#132B4C"))
    draw.text((margin, 64), "Same fixed test image index 00000 in every panel. This is a matched example, not a best case selection.", font=font(18), fill=rgb("#4B5C70"))
    gt = Image.open(EVIDENCE / f"{scene}_test_gt_00000.png").convert("RGB")
    labels = [("Ground truth", None), (DISPLAY["pca_angle"], "pca_angle"), (DISPLAY["angular_fps"], "angular_fps"), (DISPLAY["coverage"], "coverage")]
    for row, views in enumerate(VIEWS):
        y = 110 + row * (thumb_h + 78)
        draw.text((8, y + 75), f"{views}\nviews", font=font(18, True), fill=rgb("#17365D"))
        for col, (label, method) in enumerate(labels):
            x = margin + col * (thumb_w + gap)
            if method is None:
                image = gt
                subtitle = "held out reference"
            else:
                image = Image.open(EVIDENCE / run_id(scene, method, views) / "test_render_00000.png").convert("RGB")
                m = metrics[scene][views][method]
                subtitle = f"{m['PSNR']:.2f} dB | {m['SSIM']:.3f} | {m['LPIPS']:.3f}"
            image.thumbnail((thumb_w, thumb_h))
            tile = Image.new("RGB", (thumb_w, thumb_h), "#F7F9FB")
            tile.paste(image, ((thumb_w - image.width) // 2, (thumb_h - image.height) // 2))
            canvas.paste(tile, (x, y + 56))
            add_label(draw, (x, y, x + thumb_w, y + 56), label, subtitle)
    canvas.save(output)


def shade(cell, fill: str):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_text(cell, text: str, bold: bool = False, color: str | None = None, size: int = 9, center: bool = False):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    r.font.name = "Aptos"
    r._element.rPr.rFonts.set(qn("w:ascii"), "Aptos")
    r._element.rPr.rFonts.set(qn("w:hAnsi"), "Aptos")
    if color:
        r.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def set_table_borders(table):
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:color"), "D9D9D9")
        borders.append(el)
    tbl_pr.append(borders)


def add_table(doc: Document, headers: list[str], rows: list[list[str]], widths: list[float]):
    table = doc.add_table(rows=1, cols=len(headers))
    table.autofit = False
    set_table_borders(table)
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.width = Inches(widths[i])
        shade(cell, NAVY)
        set_cell_text(cell, h, bold=True, color="FFFFFF", size=8, center=True)
    for ri, row in enumerate(rows):
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].width = Inches(widths[i])
            if ri % 2 == 1:
                shade(cells[i], PALE)
            set_cell_text(cells[i], str(value), size=8, center=i >= 1)
    doc.add_paragraph().paragraph_format.space_after = Pt(3)
    return table


def style_doc(doc: Document):
    sec = doc.sections[0]
    sec.top_margin = Inches(0.65)
    sec.bottom_margin = Inches(0.65)
    sec.left_margin = Inches(0.7)
    sec.right_margin = Inches(0.7)
    sec.page_width = Inches(8.5)
    sec.page_height = Inches(11)
    styles = doc.styles
    for style_name, size, color, bold in [("Normal", 10.5, "1F2937", False), ("Title", 24, "000000", True), ("Heading 1", 15, "000000", True), ("Heading 2", 12, "000000", True), ("Caption", 8.5, "4B5C70", False)]:
        style = styles[style_name]
        style.font.name = "Aptos"
        style._element.rPr.rFonts.set(qn("w:ascii"), "Aptos")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Aptos")
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.font.bold = bold
        style.paragraph_format.space_after = Pt(6)
    for name in ["Heading 1", "Heading 2"]:
        styles[name].paragraph_format.space_before = Pt(14)
        styles[name].paragraph_format.keep_with_next = True
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("DirectFisheye GS selection study | seed 0 results | 22 November 2026").font.size = Pt(8)


def add_paragraph(doc: Document, text: str, bold_prefix: str | None = None):
    p = doc.add_paragraph()
    if bold_prefix and text.startswith(bold_prefix):
        r = p.add_run(bold_prefix)
        r.bold = True
        p.add_run(text[len(bold_prefix):])
    else:
        p.add_run(text)
    return p


def build_doc(metrics: dict) -> Path:
    doc = Document()
    style_doc(doc)
    title = doc.add_paragraph(style="Title")
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    title.add_run("DirectFisheye GS selection study results")
    p = doc.add_paragraph("Chairs and Globe | completed seed 0 core matrix | 22 November 2026")
    p.runs[0].italic = True
    p.paragraph_format.space_after = Pt(14)

    chairs_gain = metrics["chairs"][24]["coverage"]["PSNR"] - metrics["chairs"][24]["pca_angle"]["PSNR"]
    globe_gain = metrics["globe"][24]["coverage"]["PSNR"] - metrics["globe"][24]["pca_angle"]["PSNR"]
    add_paragraph(doc, (
        f"All 12 planned seed 0 runs are complete. At 24 training views, the static coverage selector improves mean held out PSNR over PCA angle by {chairs_gain:+.3f} dB on Chairs and {globe_gain:+.3f} dB on Globe. "
        "At 12 views, the advantage does not reproduce consistently, so these are promising scene and budget specific findings rather than a final general claim."
    ))

    doc.add_paragraph("Common protocol", style="Heading 1")
    add_table(doc, ["Item", "Fixed setting"], [
        ["Scenes and split", "Chairs: 219 images, 191 candidate training images, 28 fixed test images. Globe: 216 images, 189 candidates, 27 fixed tests."],
        ["Input and geometry", "Native fisheye DirectFisheye GS with frozen full scene COLMAP geometry. No image undistortion."],
        ["Selection budgets", "12 and 24 training images, selected from the frozen candidate pool."],
        ["Training", "30,000 iterations, batch size 2, reciprocal CVO preset, seed 0, automatic image handling, and final EMA averaging."],
        ["Evaluation", "PSNR and SSIM higher is better; LPIPS lower is better. All values average the same frozen held out images within each scene."],
        ["Interpretation boundary", "Full scene COLMAP geometry is test assisted. Test RGB and test observation tracks are excluded from selection and training. Compare methods within a scene, not raw values across scenes."],
    ], [1.55, 5.35])

    doc.add_paragraph("Selection methods", style="Heading 1")
    add_paragraph(doc, "PCA angle baseline. Candidate camera centres are projected onto the first two PCA axes around their mean. Nearest unused cameras are selected at equally spaced angular targets in that fitted plane.")
    add_paragraph(doc, "3D angular FPS. Camera directions are measured from the coordinate wise median of all frozen COLMAP scene points. The method starts from the most separated pair and iteratively selects the candidate furthest from its nearest selected direction.")
    add_paragraph(doc, "Static coverage. A fixed subset is selected before training using COLMAP point visibility and recorded point to camera directions, with equal total weight per eligible point. It is a custom static adaptation inspired by COVER, not the published COVER method.")

    doc.add_paragraph("Mean held out results", style="Heading 1")
    add_paragraph(doc, "Each row is one completed 30,000 iteration run. Delta PSNR is calculated against PCA angle at the same scene and view budget.")
    for scene in SCENES:
        doc.add_paragraph(scene.capitalize(), style="Heading 2")
        rows = []
        for views in VIEWS:
            pca = metrics[scene][views]["pca_angle"]["PSNR"]
            for method in METHODS:
                m = metrics[scene][views][method]
                delta = m["PSNR"] - pca
                rows.append([str(views), DISPLAY[method], f"{m['PSNR']:.3f}", f"{m['SSIM']:.4f}", f"{m['LPIPS']:.4f}", "reference" if method == "pca_angle" else f"{delta:+.3f}"])
        add_table(doc, ["Views", "Method", "PSNR dB", "SSIM", "LPIPS", "Delta PSNR"], rows, [0.55, 1.7, 0.85, 0.8, 0.8, 1.1])

    doc.add_picture(str(ASSETS / "psnr_by_budget.png"), width=Inches(7.0))
    caption = doc.add_paragraph("Figure 1. Held out mean PSNR by budget and method. Lines are separated by scene because absolute scores should not be compared across scenes.", style="Caption")
    caption.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph("Matched held out renders", style="Heading 1")
    add_paragraph(doc, "The following figures use the same held out test image index 00000 across the three methods at each budget. They are illustrative only; the mean scores above use every frozen test image.")
    for scene in SCENES:
        doc.add_picture(str(ASSETS / f"{scene}_matched_render_comparison.png"), width=Inches(7.0))
        caption = doc.add_paragraph(f"Figure. {scene.capitalize()} predictions on a matched held out view. Captions show PSNR dB, SSIM, and LPIPS for each prediction.", style="Caption")
        caption.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph("What the completed matrix shows", style="Heading 1")
    c12 = metrics["chairs"][12]["coverage"]["PSNR"] - metrics["chairs"][12]["pca_angle"]["PSNR"]
    g12 = metrics["globe"][12]["coverage"]["PSNR"] - metrics["globe"][12]["pca_angle"]["PSNR"]
    add_paragraph(doc, f"At 24 views, static coverage is the best of the three methods on both scenes by mean PSNR: {chairs_gain:+.3f} dB relative to PCA on Chairs and {globe_gain:+.3f} dB on Globe. It also has the best SSIM and lowest LPIPS in both 24 view rows.")
    add_paragraph(doc, f"At 12 views, the pattern changes. Static coverage is essentially tied with PCA in Chairs ({c12:+.3f} dB) and lower in Globe ({g12:+.3f} dB). 3D angular FPS is lower in mean PSNR than PCA in all four completed scene by budget comparisons, though individual secondary metrics can differ.")
    add_paragraph(doc, "The result is therefore not simply that one selector always wins. It indicates that a scene aware static selector can improve held out quality at the moderate 24 view budget, but its effect should be tested across random seeds before a broader conclusion.")

    doc.add_paragraph("Next validation and meeting discussion", style="Heading 1")
    add_paragraph(doc, "The completed seed 0 matrix is sufficient for tomorrow's methodological discussion. The natural seed 1 confirmation is PCA angle versus static coverage at 24 views for Chairs and Globe: four runs total. This directly tests whether the two observed 24 view gains survive a different training randomization. A supervisor can decide whether to add the 12 view comparison as a robustness condition.")
    add_paragraph(doc, "For the meeting, discuss whether the research contribution should focus on deterministic static view selection under native fisheye imaging, the test assisted geometry limitation, and the minimum validation needed before comparing with regular perspective view selection literature.")

    doc.add_paragraph("Sources and reproducibility", style="Heading 1")
    add_paragraph(doc, "DirectFisheye GS code and project protocol: https://github.com/sofiacostap/TRDP_fisheyeGS")
    add_paragraph(doc, "Partner reference package: https://github.com/shihabmuhtasim/SPARSE_VIEW_FISHEYE_GS")
    add_paragraph(doc, "DirectFisheye GS: https://github.com/Metaverse-AI-Lab-THU/DirectFisheye-GS")
    add_paragraph(doc, "The accompanying meeting package retains each completed result JSON, per view metrics, the frozen selection manifests, and a matched render for every condition. Checkpoints and dense render folders remain on CREMI and are intentionally not copied locally.")

    output = OUT / "DirectFisheyeGS_Selection_Study_Report_2026-11-22.docx"
    doc.save(output)
    return output


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    metrics = load_metrics()
    prepare_export(metrics)
    draw_psnr_plot(metrics, ASSETS / "psnr_by_budget.png")
    for scene in SCENES:
        draw_contact_sheet(scene, metrics, ASSETS / f"{scene}_matched_render_comparison.png")
    out = build_doc(metrics)
    print(out)


if __name__ == "__main__":
    main()
