#!/usr/bin/env python3
"""Render a WritePitch markdown resume to an ATS-safe DOCX and, optionally, PDF.

Usage:
  python3 render_resume.py resume_v3.md --format docx|pdf|both [--out DIR] [--name Firstname_Lastname_Resume_Company_Role]

Markdown it understands: '# ' name, '## ' section heading, '### ' role line, '- ' bullet,
'**bold**', plain paragraphs. Output is single column, Calibri 10.5pt, no tables, no
headers or footers. PDF needs LibreOffice (soffice) on PATH; otherwise only DOCX is made.
Needs: pip install python-docx
"""
import argparse
import os
import re
import shutil
import subprocess
import sys

try:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Pt, Inches
except ImportError:
    sys.exit("python-docx is required: pip install python-docx")


def add_runs(par, text, size=None, bold=False):
    for part in re.split(r"(\*\*[^*]+\*\*)", text):
        if not part:
            continue
        r = par.add_run(part[2:-2] if part.startswith("**") else part)
        r.bold = bold or part.startswith("**")
        if size:
            r.font.size = Pt(size)


def build_docx(md_path, docx_path):
    doc = Document()
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(0.6)
        s.left_margin = s.right_margin = Inches(0.7)
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(10.5)
    st.paragraph_format.space_after = Pt(2)

    with open(md_path, encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n")
            if not line.strip():
                continue
            if line.startswith("# "):
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                add_runs(p, line[2:].strip(), size=18, bold=True)
            elif line.startswith("## "):
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(8)
                add_runs(p, line[3:].strip().upper(), size=11.5, bold=True)
            elif line.startswith("### "):
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(4)
                add_runs(p, line[4:].strip(), bold=True)
            elif re.match(r"^\s*[-*]\s+", line):
                p = doc.add_paragraph(style="List Bullet")
                add_runs(p, re.sub(r"^\s*[-*]\s+", "", line))
            else:
                p = doc.add_paragraph()
                add_runs(p, line.strip())
    doc.save(docx_path)


def to_pdf(docx_path, out_dir):
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        print("LibreOffice not found; PDF skipped. Open the DOCX and export to PDF instead.")
        return None
    subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", out_dir, docx_path],
                   check=True, capture_output=True)
    return os.path.splitext(docx_path)[0] + ".pdf"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("markdown")
    ap.add_argument("--format", choices=["docx", "pdf", "both"], default="docx")
    ap.add_argument("--out", default=None)
    ap.add_argument("--name", default=None, help="file name without extension")
    a = ap.parse_args()

    out = a.out or os.path.dirname(os.path.abspath(a.markdown))
    os.makedirs(out, exist_ok=True)
    name = a.name or os.path.splitext(os.path.basename(a.markdown))[0]
    docx_path = os.path.join(out, name + ".docx")
    build_docx(a.markdown, docx_path)
    made = [docx_path]
    if a.format in ("pdf", "both"):
        pdf = to_pdf(docx_path, out)
        if pdf:
            made.append(pdf)
        if a.format == "pdf" and pdf:
            os.remove(docx_path)
            made.remove(docx_path)
    for m in made:
        print("Wrote", m)


if __name__ == "__main__":
    main()
