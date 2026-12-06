#!/usr/bin/env python3
"""Rebuild _corpus/text/ from the 13 PDFs in _corpus/prior-winners/.

This is step 1 of the measurement pipeline. The PDFs are gitignored for
licensing, so a clean clone cannot run measure.py until it has them; this
script is what makes the pipeline reproducible for anyone who does.

Steps:
  1. extract.py  -> _corpus/text/*.txt, _meta.json, _metrics.json   (this file)
  2. measure.py  -> _measure/measure.json
  3. score.py    -> _measure/score.json
  4. detect.py   -> _measure/detect.json

Run: /tmp/pdfenv2/bin/python _measure/extract.py
"""
import json
import re
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT / "_corpus" / "prior-winners"
TEXT_DIR = ROOT / "_corpus" / "text"

# The hand-assigned display names, keyed by a distinctive substring of the file.
# Order matters only for matching _metrics.json positionally against _meta.json,
# which measure/score/detect rely on.
NAMES = [
    ("1e6e84635d94919b", "AutoSteer (SAE+RL steering)"),
    ("34cfe08c7e0ccb1f", "Minecraft Diamond Maximizer"),
    ("373c1ca033219829", "CoT attacks overseers"),
    ("44832432654d00b4", "Sandbag detection via noise"),
    ("4e1a1d7262142193", "K-12 AI policy memo"),
    ("933568945b8b5918", "Robust unlearning (bioweapons)"),
    ("9c62d9d0e0d603ea", "AI Alignment Graph tool"),
    ("Apart_report", "Replay test for collusion"),
    ("a80459c1dc2650cc", "Temporal coherence economics"),
    ("a959110f9048d184", "Self-preference steering vector"),
    ("d86511e32d5c45cd", "DarkForest startup"),
    ("e2b7a5c05b836cba", "AntiMidas startup"),
    ("eb495382d074fc37", "SCAM deepfake demo"),
]

SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z(\[])")


def name_for(fname):
    for key, name in NAMES:
        if fname.startswith(key):
            return name
    raise SystemExit(f"unmatched PDF: {fname} -- add it to NAMES in extract.py")


def main():
    TEXT_DIR.mkdir(exist_ok=True)
    pdfs = sorted(PDF_DIR.glob("*.pdf"))
    # present the files in the NAMES order so positional joins downstream hold
    pdfs.sort(key=lambda p: next(i for i, (k, _) in enumerate(NAMES) if p.name.startswith(k)))

    meta, metrics = [], []
    for pdf in pdfs:
        name = name_for(pdf.name)
        slug = re.sub(r"[^A-Za-z0-9]+", "_", pdf.stem)[:48]
        doc = pymupdf.open(pdf)
        pages = []
        for i, page in enumerate(doc):
            pages.append(f"[PAGE {i + 1}]\n" + page.get_text())
        text = "\n\n".join(pages)
        (TEXT_DIR / f"{slug}.txt").write_text(text)

        words = len(text.split())
        # abstract: bounded by the words 'Abstract' and 'Introduction' or 'Keywords'
        m = re.search(r"abstract\b(.{40,2400}?)(?:\n\s*(?:keywords|1\.?\s+introduction|introduction)\b)",
                      text, re.I | re.S)
        abs_len = len(m.group(1).split()) if m else 0
        figs = len({x for x in re.findall(r"Figure\s+([A-Z]?\d+[a-z]?)", text)})
        tabs = len({x for x in re.findall(r"Table\s+([A-Z]?\d+[a-z]?)", text)})
        refs = len({x for x in re.findall(r"arXiv:\s*(\d{4}\.\d{4,5})", text)})

        meta.append({"file": pdf.name, "slug": slug,
                     "pages": len(doc), "chars": len(text), "words": words})
        metrics.append({"name": name, "words": words, "abs": abs_len,
                        "figs": figs, "tabs": tabs, "refs": refs})
        print(f"{name:38} pages={len(doc):2} words={words:5} abs={abs_len:4} "
              f"figs={figs:2} tabs={tabs:2} refs={refs}")

    (TEXT_DIR / "_meta.json").write_text(json.dumps(meta, indent=1))
    (TEXT_DIR / "_metrics.json").write_text(json.dumps(metrics, indent=1))
    print(f"\nwrote {len(meta)} papers to {TEXT_DIR}")


if __name__ == "__main__":
    main()
