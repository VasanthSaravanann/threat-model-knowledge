#!/usr/bin/env python3
"""Build PAPER.docx from PAPER.md using the official Apart Research submission template.

Single source of truth: PAPER.md. This script parses a constrained Markdown subset
(headings, paragraphs, bold/italic/code spans, pipe tables, figures, lists,
fenced code) and writes it into the template, so the submission keeps the
supplied cover block, styles and fonts.

    python3 paper/build_docx.py            # -> PAPER.docx
    python3 paper/build_docx.py --check    # also prints abstract word count

Requires python-docx. No network.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "template" / "submission_template.docx"
SOURCE = ROOT / "PAPER.md"
OUT = ROOT / "PAPER.docx"

PAGE_WIDTH_CM = 16.5
TABLE_FONT_PT = 8.0
CAPTION_PT = 8.0
BODY_PT = 10.0

# figure widths in cm: narrow diagrams need more room for their type
FIG_WIDTH_CM = {"F1_mechanism": 10.2}
DEFAULT_FIG_WIDTH_CM = 8.8

# ---------------------------------------------------------------- markdown parse


def parse_markdown(text: str):
    """Return (title, subtitle, author, blocks[(kind, payload)])."""
    raw = text.splitlines()

    # front matter, consumed in order: "# title", optional "## subtitle", author line
    title = subtitle = author = ""
    idx = 0
    for n, ln in enumerate(raw):
        if ln.startswith("# "):
            title = ln[2:].strip()
            idx = n + 1
            break
    while idx < len(raw) and not raw[idx].strip():
        idx += 1
    if idx < len(raw) and raw[idx].startswith("## "):
        subtitle = raw[idx][3:].strip()
        idx += 1
        while idx < len(raw) and not raw[idx].strip():
            idx += 1
    if idx < len(raw) and raw[idx].strip() and not raw[idx].lstrip().startswith("#"):
        author = raw[idx].strip()
        idx += 1

    lines = raw[idx:]
    blocks: list[tuple[str, object]] = []
    i = 0
    buf: list[str] = []

    def flush():
        if buf:
            blocks.append(("p", " ".join(x.strip() for x in buf)))
            buf.clear()

    while i < len(lines):
        line = lines[i]
        s = line.strip()

        if s.startswith("```"):
            flush()
            i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            blocks.append(("code", code))
            i += 1
            continue

        if not s:
            flush()
            i += 1
            continue

        if s.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                raw = lines[i].strip()
                cells = [c.strip() for c in raw.strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                    rows.append(cells)
                i += 1
            blocks.append(("table", rows))
            continue

        m = re.match(r"^!\[(.*?)\]\((.+?)\)\s*$", s)
        if m:
            flush()
            blocks.append(("figure", (m.group(1), m.group(2))))
            i += 1
            continue

        if s.startswith("## "):
            flush()
            blocks.append(("h2", s[3:].strip()))
            i += 1
            continue

        if s.startswith("### "):
            flush()
            blocks.append(("h3", s[4:].strip()))
            i += 1
            continue

        m = re.match(r"^(\d+)\.\s+(.*)$", s)
        if m:
            flush()
            blocks.append(("num", (m.group(1), m.group(2))))
            i += 1
            continue

        if s.startswith("- "):
            flush()
            blocks.append(("bullet", s[2:].strip()))
            i += 1
            continue

        buf.append(line)
        i += 1

    flush()

    # fold each table caption into the table it introduces
    folded: list[tuple[str, object]] = []
    pending_caption = None
    for kind, payload in blocks:
        if kind == "p" and re.match(r"^\*\*Table \d+\.", str(payload)):
            pending_caption = payload
            continue
        if kind == "table" and pending_caption:
            folded.append(("table", (pending_caption, payload)))
            pending_caption = None
            continue
        if pending_caption:
            folded.append(("p", pending_caption))
            pending_caption = None
        folded.append((kind, payload))
    if pending_caption:
        folded.append(("p", pending_caption))
    blocks = folded
    return title, subtitle, author, blocks


def split_inline(text: str):
    """Split a line into [(text, flags)] where flags is a set of 'b'/'i'/'m'."""
    out = []
    pattern = re.compile(r"(\*\*.+?\*\*|`[^`]+`|\*[^*]+?\*)")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            out.append((text[pos:m.start()], set()))
        tok = m.group(0)
        if tok.startswith("**"):
            out.append((tok[2:-2], {"b"}))
        elif tok.startswith("`"):
            out.append((tok[1:-1], {"m"}))
        else:
            out.append((tok[1:-1], {"i"}))
        pos = m.end()
    if pos < len(text):
        out.append((text[pos:], set()))
    return out


def fill_runs(paragraph, text: str, *, size=None, color=None):
    for chunk, flags in split_inline(text):
        run = paragraph.add_run(chunk)
        run.bold = "b" in flags
        run.italic = "i" in flags
        if "m" in flags:
            run.font.name = "Consolas"
            run.font.size = Pt(8.5)
        if size:
            run.font.size = Pt(size)
        if color:
            run.font.color.rgb = color


# ---------------------------------------------------------------- docx helpers


def set_cell_text(cell, text: str, *, bold=False, style=None):
    """Replace a cell's paragraphs with one paragraph carrying text."""
    for p in cell.paragraphs[1:]:
        p._element.getparent().remove(p._element)
    p = cell.paragraphs[0]
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    fill_runs(p, text)
    if bold:
        for r in p.runs:
            r.bold = True
    if style:
        p.style = style
    return p


def add_borders(table):
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "999999")
        borders.append(el)
    tbl_pr.append(borders)


def shade(cell, hex_fill="EFEFEF"):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), hex_fill)
    tc_pr.append(shd)


def repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    tr_pr.append(el)


def add_table(doc, rows, caption=None):
    n_cols = max(len(r) for r in rows)
    has_cap = bool(caption)
    table = doc.add_table(rows=len(rows) + (1 if has_cap else 0), cols=n_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    add_borders(table)
    offset = 0
    if has_cap:
        offset = 1
        cap_row = table.rows[0]
        merged = cap_row.cells[0].merge(cap_row.cells[n_cols - 1])
        p = merged.paragraphs[0]
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.keep_with_next = True
        fill_runs(p, caption, size=CAPTION_PT)
        for r in p.runs:
            r.font.size = Pt(CAPTION_PT)
            r.bold = True
        for cell in cap_row.cells:
            tc_pr = cell._tc.get_or_add_tcPr()
            borders = OxmlElement("w:tcBorders")
            for edge in ("top", "left", "bottom", "right"):
                el = OxmlElement(f"w:{edge}")
                el.set(qn("w:val"), "nil")
                borders.append(el)
            tc_pr.append(borders)
    for ri, row in enumerate(rows):
        for ci in range(n_cols):
            cell = table.cell(ri + offset, ci)
            text = row[ci] if ci < len(row) else ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.space_before = Pt(0)
            fill_runs(p, text, size=TABLE_FONT_PT)
            for r in p.runs:
                r.font.size = Pt(TABLE_FONT_PT)
                if ri == 0:
                    r.bold = True
            if ri == 0:
                shade(cell)
    repeat_header(table.rows[offset])
    _cannot_split(table)
    if len(rows) <= 8:
        for row in table.rows[offset:-1]:
            for cell in row.cells:
                for para in cell.paragraphs:
                    para.paragraph_format.keep_with_next = True
    return table


def _no_borders(table):
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "none")
        el.set(qn("w:sz"), "0")
        borders.append(el)
    tbl_pr.append(borders)


def _cannot_split(table):
    for row in table.rows:
        tr_pr = row._tr.get_or_add_trPr()
        el = OxmlElement("w:cantSplit")
        el.set(qn("w:val"), "true")
        tr_pr.append(el)


def add_figure(doc, caption, rel_path):
    """Figure + caption in one borderless, unsplittable cell, so no page break separates them."""
    from figures import prepare

    path = prepare(rel_path)
    table = doc.add_table(rows=1, cols=1)
    table.autofit = True
    _no_borders(table)
    _cannot_split(table)
    cell = table.cell(0, 0)
    img_p = cell.paragraphs[0]
    img_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    img_p.paragraph_format.space_before = Pt(6)
    img_p.paragraph_format.space_after = Pt(2)
    width = FIG_WIDTH_CM.get(path.stem, DEFAULT_FIG_WIDTH_CM)
    img_p.add_run().add_picture(str(path), width=Cm(width))
    cap = cell.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(6)
    fill_runs(cap, caption, size=CAPTION_PT, color=RGBColor(0x44, 0x44, 0x44))
    for r in cap.runs:
        r.italic = True
        r.font.size = Pt(CAPTION_PT)
    return table


def body_paragraph(doc, text, *, size=BODY_PT, space_after=2.5, first_line=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing = 1.06  # template default is 1.15; the cap is 8 pages
    if first_line:
        p.paragraph_format.first_line_indent = Cm(0.5)
    fill_runs(p, text, size=size)
    for r in p.runs:
        r.font.size = Pt(size)
    return p


def list_paragraph(doc, text, marker, *, size=BODY_PT):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.75)
    pf.first_line_indent = Cm(-0.55)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.06
    fill_runs(p, f"{marker}\t{text}", size=size)
    for r in p.runs:
        r.font.size = Pt(size)
    return p


# ---------------------------------------------------------------- build


def main() -> int:
    md = SOURCE.read_text()
    title, subtitle, author, blocks = parse_markdown(md)
    if not title:
        raise SystemExit("no title found in PAPER.md")

    doc = Document(str(TEMPLATE))

    # --- cover: title
    cover = doc.tables[0]
    title_para = cover.rows[0].cells[0].paragraphs[1]
    for r in list(title_para.runs):
        r._element.getparent().remove(r._element)
    title_para.add_run(title)

    # --- cover: subtitle + author block replace the 6-slot author grid
    grid_cell = cover.rows[1].cells[0]
    inner_outer = grid_cell.tables[0]          # 1x1 wrapper
    wrapper_cell = inner_outer.rows[0].cells[0]
    inner_grid = wrapper_cell.tables[0]        # 2x3 author grid
    anchor = inner_grid._tbl
    new_ps = []
    for text, italic in ((subtitle, True), (author, False)):
        p_el = OxmlElement("w:p")
        anchor.addprevious(p_el)
        p = doc.paragraphs[0].__class__(p_el, grid_cell)
        fill_runs(p, text)
        for r in p.runs:
            r.font.size = Pt(11)
            if italic:
                r.italic = True
        new_ps.append(p_el)
    # italic subtitle gets centred; drop the grid
    for p_el in new_ps:
        ppr = OxmlElement("w:pPr")
        jc = OxmlElement("w:jc")
        jc.set(qn("w:val"), "center")
        ppr.append(jc)
        p_el.insert(0, ppr)
    inner_grid._tbl.getparent().remove(inner_grid._tbl)
    # breathing room between the author block and the "With Apart Research" line
    for para in wrapper_cell.paragraphs:
        if "Apart Research" in para.text:
            para.paragraph_format.space_before = Pt(12)

    # --- abstract cell
    abstract_text = ""
    abstract_rest = []
    seen_abstract = False
    for kind, payload in blocks:
        if kind == "h2" and payload.lower().startswith("abstract"):
            seen_abstract = True
            continue
        if seen_abstract:
            if kind == "h2":
                break
            if kind == "p":
                if not abstract_text:
                    abstract_text = payload
                else:
                    abstract_rest.append(payload)
            continue
    abstract_cell = cover.rows[1].cells[0].tables[1].rows[0].cells[0]
    set_cell_text(abstract_cell, abstract_text)

    # --- drop the "how to use this template" box
    for tbl in doc.tables[1:]:
        tbl._tbl.getparent().remove(tbl._tbl)

    # --- drop every body paragraph, keep the cover table
    body = doc.element.body
    for child in list(body):
        if child.tag == qn("w:tbl"):
            continue
        if child.tag == qn("w:sectPr"):
            continue
        body.remove(child)

    # --- theory of change first (guidelines: short paragraph at the start)
    for text in abstract_rest:
        body_paragraph(doc, text)

    # --- body
    started = False
    for kind, payload in blocks:
        if kind == "table":
            if isinstance(payload, tuple):
                add_table(doc, payload[1], caption=payload[0])
            else:
                add_table(doc, payload)
            spacer = doc.add_paragraph()
            spacer.paragraph_format.space_after = Pt(0)
            spacer.paragraph_format.space_before = Pt(0)
            for r in spacer.runs:
                r.font.size = Pt(4)
            continue
        if kind == "h2":
            label = str(payload)
            if not started:
                if not re.match(r"^1\.", label):
                    continue
                started = True
            heading = doc.add_heading(label, level=2 if re.match(r"^\d", label) else 1)
            if label.lower().startswith(("references", "appendix a")):
                # "page break before" rather than an inserted break: an inserted break at the
                # bottom of a full page produces a blank page of its own
                heading.paragraph_format.page_break_before = True
            continue
        if not started:
            continue
        if kind == "h3":
            doc.add_heading(str(payload), level=3)
        elif kind == "p":
            body_paragraph(doc, str(payload))
        elif kind == "bullet":
            list_paragraph(doc, str(payload), "\u2022")
        elif kind == "num":
            list_paragraph(doc, str(payload[1]), f"{payload[0]}.")
        elif kind == "figure":
            add_figure(doc, payload[0], payload[1])
        elif kind == "code":
            for line in payload:
                p = doc.add_paragraph()
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.left_indent = Cm(0.5)
                r = p.add_run(line if line.strip() else " ")
                r.font.name = "Consolas"
                r.font.size = Pt(8.5)

    cp = doc.core_properties
    cp.title = title
    cp.subject = subtitle
    cp.author = "Vasanth Saravanan"
    cp.comments = "Submission in the official Apart Research template; generated from PAPER.md by paper/build_docx.py."
    cp.keywords = "threat modelling; security assurance; language models; evaluation methodology"

    doc.save(str(OUT))

    words = len(abstract_text.split())
    print(f"wrote {OUT.relative_to(ROOT)}  ({OUT.stat().st_size/1024:.0f} KB)")
    print(f"abstract: {words} words  (guidelines require 150-250)")
    if "--check" in sys.argv and not 150 <= words <= 250:
        print("ABSTRACT OUT OF RANGE", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
