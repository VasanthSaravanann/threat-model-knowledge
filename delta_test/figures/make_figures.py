#!/usr/bin/env python3
"""Generate the paper's three figures from the consolidated results.

Why this file exists: the published figures had no generator, and two problems
followed from that.

1. `F1_mechanism.svg` had been hand-placed, with three note lines at y=230-266
   running through the fifth arm row (y=232-272). The text overlapped the boxes in
   the PDF.
2. A four-column diagram on a 760-unit canvas placed at 9.6 cm renders 11-unit type
   at about 4 pt, and the two bar charts carried their own titles, which duplicated
   the captions ("F7 — violations by…" above a caption beginning "Figure 2:").

Every figure is now generated at the size it is printed at, so type sizes are real
points, and the numbers are parsed from `delta_test/results/FINAL.md` rather than
typed in, so a figure cannot drift from the table it illustrates.

    python3 delta_test/figures/make_figures.py            # writes all three
    python3 delta_test/figures/make_figures.py --check    # parse and report, write nothing
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FINAL = ROOT / "delta_test" / "results" / "FINAL.md"

CM = 1 / 2.54
F1_W_CM = 10.2        # placed at 10.2 cm in PAPER.docx (see paper/build_docx.py)
BAR_W_CM = 8.8        # placed at 8.8 cm
SANS = "DejaVu Sans"


# ---------------------------------------------------------------- parse FINAL.md


def _rows(markdown: str, header_first_cell: str) -> list[list[str]]:
    """Return table rows whose first cell equals header_first_cell's table."""
    out, capturing = [], False
    for line in markdown.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            if cells[0].lower().startswith(header_first_cell):
                capturing = True
                continue
            if capturing:
                out.append(cells)
        elif capturing and out:
            break
    return out


def parse_gradient() -> dict[str, tuple[float, float]]:
    """arm -> (31B %, 26B %) from the knowledge-gradient table."""
    md = FINAL.read_text()
    rows = _rows(md, "arm")
    data: dict[str, tuple[float, float]] = {}
    for cells in rows:
        if len(cells) < 3:
            continue
        arm = cells[0].replace("*", "").strip()
        nums = re.findall(r"(\d+\.\d)%", cells[-1])
        if arm in {"A", "RB", "RBS", "BI_M", "BPROP", "B", "R", "BI"} and len(nums) == 2:
            data[arm] = (float(nums[0]), float(nums[1]))
    missing = {"A", "RB", "B", "R"} - set(data)
    if missing:
        raise SystemExit(f"could not parse gradient rows for {sorted(missing)} from {FINAL}")
    return data


def parse_named() -> dict[str, tuple[float, float | None]]:
    """arm -> (named %, unnamed %) from the within-run mechanism table."""
    md = FINAL.read_text()
    rows = _rows(md, "arm | on invariants it named".replace("arm | ", ""))
    if not rows:
        # fall back: the table under the 'Within-run mechanism test' heading
        block = md.split("Within-run mechanism test", 1)[1]
        rows = _rows(block, "arm")
    data: dict[str, tuple[float, float | None]] = {}
    for cells in rows[:3]:
        arm = cells[0].replace("*", "").strip()
        named = re.search(r"(\d+\.\d)%", cells[1] if len(cells) > 1 else "")
        unnamed = re.search(r"(\d+\.\d)%", cells[2] if len(cells) > 2 else "")
        if arm in {"B", "R", "RB"} and named:
            data[arm] = (float(named.group(1)), float(unnamed.group(1)) if unnamed else None)
    if set(data) != {"B", "R", "RB"}:
        raise SystemExit(f"could not parse the named/unnamed table from {FINAL}")
    return data


# ---------------------------------------------------------------- Figure 1 (svg)


F1_BLOCKS = [
    ("unit: module contract", "spec describes function only — 43-85 words",
     "hidden invariants I1 I2 I3, machine-checked", True),
    ("arm text — five registers, content held fixed",
     "A nothing · B threat model · R requirements",
     "E checklist · M mismatched (a model for another system)", True),
    ("implementer — one fixed model per corpus",
     "temperature 0.7-0.8, seed recorded, one gated repair", None, False),
    ("judge — 3 hidden invariants + functional gate",
     "each violation attributed to the invariant it breaks", None, False),
    ("outcome — violations / 3 invariants, intention-to-treat",
     "cluster bootstrap · sign-flip permutation · Holm", None, False),
]
F1_UNITS_W = BAR_W_CM / F1_W_CM  # unused guard against silent re-scaling


def build_f1_svg() -> str:
    # geometry in points, sized to the printed width so 11 pt type stays 11 pt
    width = F1_W_CM * CM * 72
    pad = 14
    box_w = width - 2 * pad
    block_h, gap, top = 33, 13, 4
    heights = [block_h + (12 if b[2] else 0) for b in F1_BLOCKS]
    ys, y = [], top
    for h in heights:
        ys.append((y, h))
        y += h + gap
    height = y - gap + top

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.1f}" height="{height:.1f}" '
        f'viewBox="0 0 {width:.1f} {height:.1f}" font-family="Georgia,serif">',
        "<defs><marker id='a' markerWidth='6' markerHeight='6' refX='4.5' refY='2' "
        "orient='auto'><path d='M0,0 L4.5,2 L0,4 z' fill='#777'/></marker></defs>",
    ]
    for i, ((title, l2, l3, tinted), (y0, h)) in enumerate(zip(F1_BLOCKS, ys)):
        fill = "#f4f1ea" if tinted else "#ffffff"
        out.append(f'<rect x="{pad}" y="{y0:.1f}" width="{box_w:.1f}" height="{h}" '
                   f'fill="{fill}" stroke="#333"/>')
        out.append(f'<text x="{pad + 9}" y="{y0 + 14:.1f}" font-size="10.2" '
                   f'font-weight="bold">{title}</text>')
        if l2:
            out.append(f'<text x="{pad + 9}" y="{y0 + 25:.1f}" font-size="9" '
                       f'fill="#333">{l2}</text>')
        if l3:
            out.append(f'<text x="{pad + 9}" y="{y0 + 35:.1f}" font-size="9" '
                       f'fill="#333">{l3}</text>')
        if i + 1 < len(F1_BLOCKS):
            mid = width / 2
            out.append(f'<line x1="{mid:.1f}" y1="{y0 + h:.1f}" x2="{mid:.1f}" '
                       f'y2="{y0 + h + gap - 5:.1f}" stroke="#777" marker-end="url(#a)"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- bars


def draw_bars(path: Path, labels: list[str], series: list[tuple[str, list[float]]],
              colours: list[str], ylabel: str, width_cm: float = BAR_W_CM,
              height_cm: float = 4.6, annotate: bool = True) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans"],
        "font.size": 8.8,
        "axes.labelsize": 8.8,
        "xtick.labelsize": 8.2,
        "ytick.labelsize": 8.2,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 300,
    })
    n = len(series)
    fig, ax = plt.subplots(figsize=(width_cm * CM, height_cm * CM))
    import numpy as np

    x = np.arange(len(labels))
    bw = 0.8 / max(n, 1)
    for i, ((name, vals), colour) in enumerate(zip(series, colours)):
        off = (i - (n - 1) / 2) * bw
        bars = ax.bar(x + off, vals, width=bw * 0.92, color=colour,
                      label=name, edgecolor="white", linewidth=0.4)
        if annotate:
            for bar, v in zip(bars, vals):
                if v is None:
                    continue
                ax.annotate(f"{v:.1f}", (bar.get_x() + bar.get_width() / 2, v),
                            textcoords="offset points", xytext=(0, 1.5),
                            ha="center", fontsize=7.2)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, max(max(v for _, s in series for v in s if v is not None) * 1.18, 1))
    if n > 1:
        ax.legend(frameon=False, fontsize=7.8, ncol=n, loc="upper center",
                  bbox_to_anchor=(0.5, 1.16), handlelength=1.0, columnspacing=1.2)
    ax.grid(axis="y", color="#e5e5e5", linewidth=0.5)
    ax.set_axisbelow(True)
    fig.tight_layout(pad=0.3)
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def rasterise_svg(svg: Path, png: Path) -> bool:
    """SVG -> PNG. qlmanage (macOS) first, headless Chrome second, nothing else."""
    import shutil
    import subprocess

    if shutil.which("qlmanage"):
        subprocess.run(["qlmanage", "-t", "-s", "1600", "-o", str(png.parent), str(svg)],
                       capture_output=True)
        produced = png.parent / (svg.name + ".png")
        if produced.exists():
            produced.replace(png)
            return True
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if Path(chrome).exists():
        subprocess.run(
            [chrome, "--headless", "--disable-gpu", "--hide-scrollbars",
             "--window-size=1300,1100", "--default-background-color=FFFFFF",
             f"--screenshot={png}", svg.as_uri()],
            capture_output=True,
        )
        return png.exists()
    return False


def main() -> int:
    check_only = "--check" in sys.argv
    grad = parse_gradient()
    named = parse_named()

    print("gradient:", {k: grad[k] for k in ("A", "RB", "RBS", "BI_M", "B", "R") if k in grad})
    print("named/unnamed:", named)
    if check_only:
        return 0

    svg = HERE / "F1_mechanism.svg"
    svg.write_text(build_f1_svg())
    print(f"wrote {svg.name} ({svg.stat().st_size} bytes)")
    png = HERE / "F1_mechanism.png"
    if rasterise_svg(svg, png):
        print(f"wrote {png.name} ({png.stat().st_size} bytes)")
    else:
        print("no SVG rasteriser found; F1_mechanism.png is stale", file=sys.stderr)
        return 1

    # Figure 2 — coverage vs outcome (named / not named)
    draw_bars(
        HERE / "F7_dose.png",
        ["B named", "R named", "RB named", "RB unnamed"],
        [("violation rate", [named["B"][0], named["R"][0], named["RB"][0], named["RB"][1] or 0.0])],
        ["#3b6ea5", "#3b6ea5", "#c8763c", "#c8763c"],
        "% of invariants violated",
        height_cm=4.2,
    )

    # Figure 3 — corpus 6 rates by arm, both implementers
    arms = ["A", "RB", "B", "R"]
    draw_bars(
        HERE / "F6_specificity.png",
        arms,
        [("31B", [grad[a][0] for a in arms]),
         ("26B", [grad[a][1] for a in arms])],
        ["#3b6ea5", "#c8763c"],
        "% of hidden invariants violated",
        height_cm=4.4,
    )
    print("wrote F7_dose.png, F6_specificity.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
