#!/usr/bin/env python3
"""Re-measure the 13-paper corpus on the quantities SKILL.md asserts.

Closes A7 (§20.4): table payload could not be measured on booktabs tables.
Method: reconstruct table rows from text coordinates instead of ruled lines.

A row is a y-band whose words contain >=2 tokens with an inter-token x-gap
larger than the page's median inter-word gap, and at least one numeric token.
Table extent = from its caption line until the next caption line or a
prose block (a y-band whose x-gaps are all < 1.6x median).

Outputs _measure/measure.json. Pure stdlib + pymupdf.
"""
import json
import re
import statistics
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
TEXT_DIR = ROOT / "_corpus" / "text"
OUT = Path(__file__).resolve().parent / "measure.json"

NUM = re.compile(r"^[(\[]?[-+]?[\d][\d,.]*[)\]]?%?$")
CAP_TAB = re.compile(r"^\s*(Table|TABLE)\s+([A-Z]?\d+[a-z]?)\s*[:.\u2014\u2013]")
CAP_FIG = re.compile(r"^\s*(Figure|Fig\.|FIGURE)\s+([A-Z]?\d+[a-z]?)\b")
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z(\[])")
WORD = re.compile(r"\S+")


def bands(page):
    """Group words into y-bands (visual lines)."""
    words = page.get_text("words")  # x0,y0,x1,y1,word,block,line,wordno
    rows = {}
    for w in words:
        key = round(w[1] / 3.0)  # 3pt bucket
        rows.setdefault(key, []).append(w)
    out = []
    for key in sorted(rows):
        ws = sorted(rows[key], key=lambda t: t[0])
        out.append(ws)
    return out


def x_gaps(ws):
    return [ws[i + 1][0] - ws[i][2] for i in range(len(ws) - 1)]


def analyse_pdf(path):
    doc = pymupdf.open(path)
    npages = len(doc)
    raster = 0
    drawings = 0
    for p in doc:
        raster += len(p.get_images(full=True))
        drawings += len(p.get_drawings())

    # ---- table row reconstruction ----
    all_gaps = []
    page_bands = []
    for p in doc:
        bs = bands(p)
        page_bands.append(bs)
        for ws in bs:
            if len(ws) >= 2:
                all_gaps.extend(x_gaps(ws))
    med_gap = statistics.median(all_gaps) if all_gaps else 2.0

    table_caps = []
    fig_caps = []
    table_rows = {}   # label -> list of row y-bands

    def is_body(ws):
        """A table body line: wide inter-cell gaps and at least one numeric cell."""
        if len(ws) < 2:
            return False
        gaps = x_gaps(ws)
        wide = sum(1 for g in gaps if g > max(6.0, 1.4 * med_gap))
        numeric = sum(1 for w in ws if NUM.match(w[4]))
        return wide >= 1 and numeric >= 1

    for pi, bs in enumerate(page_bands):
        for bi, ws in enumerate(bs):
            text = " ".join(w[4] for w in ws)
            mt = CAP_TAB.match(text)
            mf = CAP_FIG.match(text)
            if mf:
                fig_caps.append({"label": mf.group(2), "page": pi + 1, "text": text[:120]})
                continue
            if not mt:
                continue
            # a caption is short and is either followed by ':' / '.' / em-dash,
            # or sits directly beside a table body. Cross-references mid-paragraph
            # are long prose bands and fail the length test.
            label = mt.group(2)
            nwords = len(WORD.findall(text))
            body_above = bi > 0 and is_body(bs[bi - 1])
            body_below = bi + 1 < len(bs) and is_body(bs[bi + 1])
            if nwords > 60:
                continue
            table_caps.append({"label": label, "page": pi + 1, "text": text[:160]})
            rows = table_rows.setdefault(label, [])

            def harvest(start, step):
                """Collect consecutive body bands, skipping whitespace bands,
                stopping at a prose band once a body has been seen."""
                got, blanks, seen_body = [], 0, False
                j = start
                while 0 <= j < len(bs) and len(got) < 40:
                    w = bs[j]
                    if is_body(w):
                        got.append({"page": pi + 1, "n_cells_est": len(x_gaps(w)) + 1})
                        seen_body, blanks = True, 0
                    else:
                        nm = len(WORD.findall(" ".join(x[4] for x in w)))
                        if seen_body and (nm >= 6 or 0 < blanks >= 2):
                            break
                        blanks += 1
                        if blanks > 4:
                            break
                    j += step
                return got

            up = harvest(bi - 1, -1) if bi > 0 else []
            down = harvest(bi + 1, 1) if bi + 1 < len(bs) else []
            rows.extend(up if len(up) >= len(down) else down)

    # dedupe caption instances: a label can begin a line more than once
    # (cross-reference at the start of a paragraph), keep the first sighting
    seen = {}
    for c in table_caps:
        seen.setdefault(c["label"], c)
    distinct_labels = sorted(seen)

    sizes = {k: len(v) for k, v in table_rows.items()}
    row_cells = [c["n_cells_est"] for v in table_rows.values() for c in v]
    populated = {k: n for k, n in sizes.items() if n > 0}

    # ---- text measures ----
    txt_path = TEXT_DIR / (path.stem.replace("-", "_")[:48] + ".txt")
    return dict(
        pages=npages,
        raster=raster,
        drawings=drawings,
        table_caps=table_caps,
        n_table_caps=len(table_caps),
        distinct_table_labels=distinct_labels,
        n_distinct_tables=len(distinct_labels),
        fig_caps=fig_caps,
        n_fig_caps=len(fig_caps),
        n_distinct_figs=len({c["label"] for c in fig_caps}),
        table_sizes=sizes,
        n_tables_populated=len(populated),
        median_table_rows=(statistics.median(list(populated.values())) if populated else 0),
        max_table_rows=(max(populated.values()) if populated else 0),
        total_table_rows=sum(populated.values()),
        median_cells_per_row=(statistics.median(row_cells) if row_cells else 0),
        med_x_gap=round(med_gap, 2),
    )


def text_measures(slug):
    f = TEXT_DIR / (slug + ".txt")
    if not f.exists():
        return {}
    t = f.read_text(errors="ignore")
    t = re.sub(r"\[PAGE \d+\]|---PAGE---|\f", " ", t)
    words = WORD.findall(t)
    sents = [s for s in SENT_SPLIT.split(t) if len(WORD.findall(s)) >= 3]
    lens = sorted(len(WORD.findall(s)) for s in sents)
    nums = sum(1 for w in words if any(ch.isdigit() for ch in w))
    return dict(
        words=len(words),
        n_sentences=len(lens),
        median_sentence=(statistics.median(lens) if lens else 0),
        mean_sentence=round(statistics.mean(lens), 1) if lens else 0,
        p90_sentence=(lens[int(0.9 * (len(lens) - 1))] if lens else 0),
        numerals_per_1k=round(1000.0 * nums / max(1, len(words)), 1),
    )


def main():
    meta = json.load(open(TEXT_DIR / "_meta.json"))
    metrics = {m["name"]: m for m in json.load(open(TEXT_DIR / "_metrics.json"))}
    rows = []
    for m in meta:
        pdf = ROOT / "_corpus" / "prior-winners" / m["file"]
        rec = {"file": m["file"], "slug": m["slug"], "meta": m}
        rec.update(analyse_pdf(pdf))
        rec.update(text_measures(m["slug"]))
        rows.append(rec)
        print(f"{rec['slug'][:26]:28} p={rec['pages']:2} tab={rec['n_distinct_tables']:2} "
              f"rows={rec['total_table_rows']:3} med={rec['median_table_rows']:4} "
              f"fig={rec['n_distinct_figs']:2} sent={rec.get('median_sentence')} "
              f"num1k={rec.get('numerals_per_1k')}")
    OUT.write_text(json.dumps({"papers": rows, "metrics_by_name": metrics}, indent=1))
    print("\nwrote", OUT)


if __name__ == "__main__":
    main()
