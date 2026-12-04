#!/usr/bin/env python3
"""Build the Project Lighthouse exercise pack into ../site/files.

Needs python-docx, openpyxl, Pillow, LibreOffice (soffice) and pdftoppm.
Run from anywhere:  python3 exercise-pack/generator/build_pack.py
"""
import random
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from openpyxl import Workbook
from openpyxl.styles import Font
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).parent))
from content_dataroom import DATAROOM  # noqa: E402
from content_deal import LOI, MEMO, NDA, PLAYBOOK, REVENUE  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "site" / "files"
NOTICE = "Fictional training document. Project Lighthouse exercise pack. All parties and people are invented."


def new_doc():
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(11)
    for section in doc.sections:
        section.left_margin = section.right_margin = Inches(1.1)
        section.top_margin = section.bottom_margin = Inches(1)
        footer = section.footer.paragraphs[0]
        footer.text = NOTICE
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        footer.runs[0].font.size = Pt(8)
    return doc


def para(doc, text, bold=False, align=None, size=None, space_after=8):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    if size:
        run.font.size = Pt(size)
    if align:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    return p


def heading(doc, text):
    """A real Word heading, so importers that read structure can see it."""
    h = doc.add_heading(text, level=2)
    for run in h.runs:
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
    h.paragraph_format.space_before = Pt(10)
    h.paragraph_format.space_after = Pt(4)
    return h


def signatures(doc, blocks, unsigned=False):
    para(doc, "")
    for party, name, title in blocks:
        para(doc, party, bold=True, space_after=2)
        signed = "" if unsigned or not name else f"/s/ {name}"
        para(doc, f"By: {signed or '______________________________'}", space_after=2)
        para(doc, f"Name: {name or '______________________________'}", space_after=2)
        if title or unsigned:
            para(doc, f"Title: {title or '______________________________'}", space_after=2)
        para(doc, "")


def build_contract(spec):
    doc = new_doc()
    if spec.get("draft"):
        para(doc, spec["draft"], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=9)
    para(doc, spec["title"], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=14, space_after=14)
    for text in spec.get("intro", []):
        para(doc, text, bold=text.startswith("Re:") or text == "STRICTLY CONFIDENTIAL")
    for title, paragraphs in spec["sections"]:
        heading(doc, title)
        for text in paragraphs:
            para(doc, text)
    if not spec.get("letter"):
        para(doc, "IN WITNESS WHEREOF, the parties have executed this Agreement as of the date first written above."
             if "LEASE" not in spec["title"] else
             "IN WITNESS WHEREOF, Landlord and Tenant have executed this Lease as of the date first written above.")
    else:
        para(doc, spec["closing"])
    signatures(doc, spec["signatures"], unsigned=spec.get("unsigned", False))
    return doc


def build_memo(spec):
    doc = new_doc()
    para(doc, spec["draft"], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=9)
    para(doc, spec["title"], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=14, space_after=14)
    for label, value in spec["memo_head"]:
        p = doc.add_paragraph()
        p.add_run(f"{label}:\t").bold = True
        p.add_run(value)
        p.paragraph_format.space_after = Pt(2)
    para(doc, "_" * 78)
    for title, paragraphs in spec["sections"]:
        heading(doc, title)
        for text in paragraphs:
            para(doc, text)
    return doc


def build_playbook(spec):
    doc = new_doc()
    para(doc, spec["title"], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=14, space_after=2)
    para(doc, spec["subtitle"], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_after=14)
    for text in spec["intro"]:
        para(doc, text)
    for issue, standard, fallback, unacceptable, guidance in spec["rules"]:
        heading(doc, issue)
        table = doc.add_table(rows=0, cols=2)
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        rows = [("Standard position", standard), ("Fallback position", fallback),
                ("Unacceptable", unacceptable), ("Guidance", guidance)]
        for label, value in rows:
            if not value:
                continue
            cells = table.add_row().cells
            cells[0].width = Inches(1.6)
            cells[1].width = Inches(4.7)
            cells[0].paragraphs[0].add_run(label).bold = True
            cells[1].paragraphs[0].add_run(value)
        para(doc, "", space_after=2)
    return doc


def build_revenue(path):
    wb = Workbook()
    ws = wb.active
    ws.title = "ARR by customer"
    ws.append(["Brightwater Analytics, Inc.: annual recurring revenue by customer as of October 31, 2026 (USD)"])
    ws["A1"].font = Font(bold=True)
    ws.append([])
    ws.append(["Customer", "Sector", "ARR (USD)", "Current term ends", "Contract in data room"])
    for cell in ws[3]:
        cell.font = Font(bold=True)
    for row in REVENUE:
        ws.append(list(row))
    last = ws.max_row
    ws.append(["Total", "", f"=SUM(C4:C{last})", "", ""])
    ws[f"A{last + 1}"].font = Font(bold=True)
    for row in ws.iter_rows(min_row=4, min_col=3, max_col=3):
        row[0].number_format = "#,##0"
    for column, width in zip("ABCDE", (48, 14, 16, 20, 24)):
        ws.column_dimensions[column].width = width
    ws.append([])
    ws.append([NOTICE])
    wb.save(path)


def to_pdf(docx_path, out_dir):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(out_dir), str(docx_path)],
                   check=True, capture_output=True)
    return out_dir / (docx_path.stem + ".pdf")


def scan_pdf(pdf_path, out_path):
    """Turn a text PDF into an image-only one, like a contract from a copier."""
    rng = random.Random(1904)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", "110", "-gray", "-png", str(pdf_path), f"{tmp}/page"], check=True)
        pages = []
        for png in sorted(Path(tmp).glob("page*.png")):
            image = Image.open(png).convert("L")
            image = image.rotate(rng.uniform(-0.9, 0.9), expand=False, fillcolor=255, resample=Image.BICUBIC)
            image = image.filter(ImageFilter.GaussianBlur(0.5))
            image = image.point(lambda value: min(255, int(value * 0.93 + 14)))
            pages.append(image.convert("RGB"))
        pages[0].save(out_path, save_all=True, append_images=pages[1:], resolution=110)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "deal").mkdir(parents=True)
    (OUT / "data-room").mkdir()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        # Deal documents stay as Word files: Mike proposes tracked changes on .docx only.
        build_contract(NDA).save(OUT / "deal" / f"{NDA['file']}.docx")
        build_playbook(PLAYBOOK).save(OUT / "deal" / f"{PLAYBOOK['file']}.docx")
        build_contract(LOI).save(OUT / "deal" / f"{LOI['file']}.docx")
        build_memo(MEMO).save(OUT / "deal" / f"{MEMO['file']}.docx")
        build_revenue(OUT / "deal" / "05_Brightwater_ARR_by_Customer.xlsx")
        # Executed data-room contracts are PDFs, as they would be in a real data room.
        for spec in DATAROOM:
            docx_path = tmp / f"{spec['file']}.docx"
            build_contract(spec).save(docx_path)
            pdf = to_pdf(docx_path, tmp)
            target = OUT / "data-room" / pdf.name
            if spec["file"].endswith("SCANNED"):
                scan_pdf(pdf, target)
            else:
                shutil.copy(pdf, target)
    with zipfile.ZipFile(OUT / "project-lighthouse-pack.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(OUT.rglob("*")):
            if path.is_file() and path.suffix != ".zip":
                archive.write(path, path.relative_to(OUT))
    for path in sorted(OUT.rglob("*")):
        if path.is_file():
            print(f"{path.stat().st_size:>9,}  {path.relative_to(OUT)}")


if __name__ == "__main__":
    main()
