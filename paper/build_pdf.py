#!/usr/bin/env python3
"""Render PAPER.pdf and audit it against the brief's page limit.

Preferred path: convert PAPER.docx with LibreOffice, so the PDF is the docx —
same pagination, same styles, same template. Fallback when LibreOffice is absent:
render the same parsed blocks to HTML with the template's typography and print
with headless Chrome (a proxy, not the artifact).

Either way the script then audits the PDF: the report body must end by page 8,
with references and appendices allowed after that. It exits non-zero if the cap
is exceeded, so a rebuild cannot silently ship a 9-page body.

    python3 paper/build_pdf.py            # build + audit
    python3 paper/build_pdf.py --audit    # audit the existing PAPER.pdf only
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_docx import parse_markdown, split_inline  # noqa: E402

SOURCE = ROOT / "PAPER.md"
HTML_OUT = ROOT / "PAPER.html"
PDF_OUT = ROOT / "PAPER.pdf"

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]

CSS = """
@page { size: Letter; margin: 25.4mm 25.4mm 22mm 25.4mm; }
* { box-sizing: border-box; }
body { font-family: Arial, Helvetica, sans-serif; font-size: 11pt; line-height: 1.15;
       color: #111; margin: 0; }
.cover { border: 1.2pt solid #111; padding: 10pt 12pt 6pt; margin-bottom: 10pt; }
h1 { font-family: "Old Standard TT", Georgia, serif; font-size: 20pt; font-weight: bold;
     text-align: center; margin: 6pt 0 4pt; }
.subtitle { font-size: 12.5pt; font-style: italic; text-align: center; margin: 0 0 10pt; }
.authors { text-align: center; font-size: 11pt; margin: 0 0 10pt; }
.authors .name { font-weight: bold; }
.venue { text-align: center; font-size: 10pt; margin: 6pt 0 2pt; }
.abstract { border: 1pt solid #333; padding: 7pt 9pt; margin: 8pt 0 12pt; }
.abstract .label { font-weight: bold; text-align: center; font-size: 12pt; margin-bottom: 4pt; }
.abstract p { font-size: 10pt; margin: 0; text-align: justify; }
h2 { font-size: 15pt; font-weight: bold; margin: 12pt 0 4pt; page-break-after: avoid; }
h3 { font-size: 11.5pt; font-weight: bold; margin: 10pt 0 4pt; page-break-after: avoid; }
p { margin: 0 0 6pt; text-align: justify; }
.lead { font-size: 10.5pt; }
table { border-collapse: collapse; width: 100%; font-size: 8.5pt; margin: 4pt 0 10pt;
        page-break-inside: avoid; }
th, td { border: 0.6pt solid #999; padding: 2.2pt 3.5pt; vertical-align: top; }
th { background: #efefef; font-weight: bold; }
figure { margin: 8pt 0 10pt; text-align: center; break-inside: avoid-page; page-break-inside: avoid; }
figure img { display: block; margin: 0 auto; width: 100%; max-width: 9.2cm; height: auto; break-inside: avoid; }
figcaption { font-size: 8.5pt; font-style: italic; color: #444; margin-top: 3pt;
             text-align: center; break-before: avoid; page-break-before: avoid; }
ul, ol { margin: 0 0 6pt 0; padding-left: 16pt; }
li { margin-bottom: 2pt; text-align: justify; }
pre { font-family: Consolas, "Courier New", monospace; font-size: 8.5pt;
      background: #f6f6f6; border-left: 2pt solid #ccc; padding: 5pt 7pt;
      white-space: pre-wrap; margin: 4pt 0 8pt; }
code { font-family: Consolas, monospace; font-size: 8.8pt; }
.pagebreak { page-break-before: always; }
.refs li { text-align: left; }
"""


def inline_md(text: str) -> str:
    out = []
    for chunk, flags in split_inline(text):
        s = html.escape(chunk)
        if "b" in flags:
            s = f"<strong>{s}</strong>"
        if "i" in flags:
            s = f"<em>{s}</em>"
        if "m" in flags:
            s = f"<code>{s}</code>"
        out.append(s)
    return "".join(out)


def build_html() -> str:
    title, subtitle, author, blocks = parse_markdown(SOURCE.read_text())
    parts = ["<!DOCTYPE html><html><head><meta charset='utf-8'>",
             f"<title>{html.escape(title)}</title><style>{CSS}</style></head><body>"]

    parts.append("<div class='cover'>")
    parts.append(f"<h1>{inline_md(title)}</h1>")
    if subtitle:
        parts.append(f"<p class='subtitle'>{inline_md(subtitle)}</p>")
    if author:
        a = inline_md(author)
        a = re.sub(r"^<strong>(.*?)</strong>", r"<span class='name'>\1</span>", a, count=1)
        parts.append(f"<p class='authors'>{a}</p>")
    parts.append("<p class='venue'>With <strong>Apart Research</strong></p>")
    parts.append("</div>")

    # abstract
    abstract = ""
    rest = []
    in_abs = False
    for kind, payload in blocks:
        if kind == "h2" and str(payload).lower().startswith("abstract"):
            in_abs = True
            continue
        if in_abs:
            if kind == "h2":
                break
            if kind == "p":
                if not abstract:
                    abstract = payload
                else:
                    rest.append(payload)
    if abstract:
        parts.append("<div class='abstract'><div class='label'>Abstract</div>"
                     f"<p>{inline_md(abstract)}</p></div>")
    for text in rest:
        parts.append(f"<p class='lead'>{inline_md(text)}</p>")

    started = False
    list_stack = None

    def close_list():
        nonlocal list_stack
        if list_stack:
            parts.append(f"</{list_stack}>")
            list_stack = None

    for kind, payload in blocks:
        if kind == "h2":
            label = str(payload)
            if not started:
                if not re.match(r"^1\.", label):
                    continue
                started = True
            close_list()
            if label.lower().startswith("appendix a"):
                parts.append("<div class='pagebreak'></div>")
            cls = " class='refs'" if label.lower().startswith("references") else ""
            parts.append(f"<h2{cls}>{inline_md(label)}</h2>")
            continue
        if not started:
            continue
        if kind == "h3":
            close_list()
            parts.append(f"<h3>{inline_md(str(payload))}</h3>")
        elif kind == "p":
            close_list()
            parts.append(f"<p>{inline_md(str(payload))}</p>")
        elif kind == "bullet":
            if list_stack != "ul":
                close_list()
                parts.append("<ul>")
                list_stack = "ul"
            parts.append(f"<li>{inline_md(str(payload))}</li>")
        elif kind == "num":
            if list_stack != "ol":
                close_list()
                parts.append("<ol>")
                list_stack = "ol"
            parts.append(f"<li>{inline_md(payload[1])}</li>")
        elif kind == "table":
            close_list()
            rows = payload
            parts.append("<table>")
            for ri, row in enumerate(rows):
                tag = "th" if ri == 0 else "td"
                cells = "".join(f"<{tag}>{inline_md(c)}</{tag}>" for c in row)
                parts.append(f"<tr>{cells}</tr>")
            parts.append("</table>")
        elif kind == "figure":
            close_list()
            caption, rel = payload
            from figures import prepare

            src = prepare(rel).resolve().as_uri()
            parts.append("<figure>"
                         f"<img src='{src}' alt='{html.escape(caption)}'>"
                         f"<figcaption>{inline_md(caption)}</figcaption></figure>")
        elif kind == "code":
            close_list()
            body = "\n".join(html.escape(x) for x in payload)
            parts.append(f"<pre>{body}</pre>")
    close_list()
    parts.append("</body></html>")
    return "\n".join(parts)


def chrome() -> str | None:
    for c in CHROME_CANDIDATES:
        if Path(c).exists():
            return c
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        path = shutil.which(name)
        if path:
            return path
    return None


SOFFICE_CANDIDATES = [
    "/Applications/LibreOffice.app/Contents/MacOS/soffice",
    "/opt/homebrew/bin/soffice",
    "soffice",
    "libreoffice",
]

BODY_CAP_PAGES = 8


def soffice() -> str | None:
    for c in SOFFICE_CANDIDATES:
        path = shutil.which(c) if "/" not in c else (c if Path(c).exists() else None)
        if path:
            # brew's wrapper can point at a cask that has moved; require the binary
            real = Path(path)
            if real.parent.name == "bin" and real.is_symlink():
                target = Path(os.path.realpath(path))
                if not target.exists():
                    continue
            return path
    return None


def audit(pdf_path: Path, *, require_body_cap: bool = True) -> int:
    """Report page count and where the report body ends. Reset by the page cap."""
    try:
        import pypdf
    except ImportError:
        print("pypdf not installed; skipping page audit")
        return 0
    reader = pypdf.PdfReader(str(pdf_path))
    pages = [pg.extract_text() or "" for pg in reader.pages]
    body_end = len(pages)
    for i, text in enumerate(pages, 1):
        head = [ln.strip() for ln in text.splitlines() if ln.strip()][:1]
        if head and head[0].lower().startswith(("references", "appendix")):
            body_end = i - 1
            break
    print(f"{pdf_path.name}: {len(pages)} pages, body ends on page {body_end} "
          f"(cap {BODY_CAP_PAGES} excluding references and appendices)")
    if require_body_cap and body_end > BODY_CAP_PAGES:
        print(f"PAGE CAP EXCEEDED: body is {body_end} pages", file=sys.stderr)
        return 2
    return 0


def main() -> int:
    if "--audit" in sys.argv:
        return audit(PDF_OUT)

    office = soffice()
    if office:
        if not (ROOT / "PAPER.docx").exists():
            print("PAPER.docx missing: run paper/build_docx.py first", file=sys.stderr)
            return 1
        cmd = [office, "--headless",
               "-env:UserInstallation=file:///tmp/pi_lo_profile",
               "--convert-to", "pdf", "--outdir", str(ROOT), str(ROOT / "PAPER.docx")]
        subprocess.run(cmd, capture_output=True, text=True)
        if PDF_OUT.exists():
            print(f"wrote {PDF_OUT.relative_to(ROOT)} from PAPER.docx "
                  f"({PDF_OUT.stat().st_size/1024:.0f} KB)")
            return audit(PDF_OUT)
        print("LibreOffice produced no PDF; falling back to the HTML render", file=sys.stderr)

    html_text = build_html()
    HTML_OUT.write_text(html_text)
    exe = chrome()
    if not exe:
        print(f"Chrome not found; HTML written to {HTML_OUT}")
        return 1
    cmd = [exe, "--headless", "--disable-gpu", "--no-pdf-header-footer",
           "--virtual-time-budget=8000",
           f"--print-to-pdf={PDF_OUT}", str(HTML_OUT)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if not PDF_OUT.exists():
        print(res.stderr[-1500:], file=sys.stderr)
        return 1
    size = PDF_OUT.stat().st_size
    pages = ""
    try:
        import pypdf
        pages = f", {len(pypdf.PdfReader(str(PDF_OUT)).pages)} pages"
    except Exception:
        pass
    print(f"wrote {PDF_OUT.relative_to(ROOT)} ({size/1024:.0f} KB{pages})")
    return audit(PDF_OUT)


if __name__ == "__main__":
    raise SystemExit(main())
