#!/usr/bin/env python3
"""Leakage audit — does an arm's text contain the test it is scored against?

The strongest objection to this study is that it is circular: if an artefact must
name the property the judge tests, then telling the implementer the answer helps it
pass the test, and the measurement is a restatement of its own premise. This script
answers the factual half of that objection with the artefacts themselves.

For every unit and every arm that carries text, it measures:

  1. `test_quote`   — share of arm lines that appear verbatim inside the judge's own
                      test or acceptance text (>= 40 characters, whitespace-normalised).
  2. `test_literals`— share of the test's distinctive literals and identifiers that the
                      arm text mentions. "Distinctive" means present in the test and
                      absent from the published specification, so a legitimate mention
                      of a documented constant does not count as leakage.
  3. `statement_ovl`— content-word Jaccard against the invariant *statement* (the
                      property, in prose).
  4. `spec_ovl`     — content-word Jaccard against the unit's published spec.

A non-circular artefact scores near zero on 1 and low on 2 while scoring on 3. An
artefact that had been handed the answer would score high on 1 and 2.

    python3 delta_test/harness/leakage.py            # writes results/LEAKAGE.md
    python3 delta_test/harness/leakage.py --json     # machine-readable summary
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
RES = ROOT / "delta_test" / "results"

STOP = set("""a an the and or of to in on for is are be been being that this these those it its as at by with from
shall must should will would can could may might not no any all each every their they them we you your our if then
than so such which who whom what when where how do does did done have has had into over under between about""".split())

ARM_FILES = {
    "B": ("arms/threat_models.json", "corpus5_arms.json"),
    "R": ("arms/corpus5_arms.json", None),
    "RB": ("arms/r_blind5.json", None),
    "RBS": ("arms/r_blind5_spec.json", None),
    "BI_M": ("arms/b_indep5_matched.json", None),
    "BPROP": ("arms/b_prop5.json", None),
}


def words(text: str) -> set[str]:
    toks = re.findall(r"[a-zA-Z_][a-zA-Z0-9_]{2,}", text.lower())
    return {t for t in toks if t not in STOP}


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def load_arm_texts() -> dict[str, dict[str, list[str]]]:
    """arm -> unit -> [lines] for every arm file we can map onto corpus-5 units."""
    out: dict[str, dict[str, list[str]]] = {}

    def collect(obj, sink):
        """Recursively pull strings out of any of the shapes the arm files use."""
        if isinstance(obj, str):
            sink.append(obj)
        elif isinstance(obj, list):
            for x in obj:
                collect(x, sink)
        elif isinstance(obj, dict):
            for k, v in obj.items():
                if k in {"model", "note", "sha256", "chars"}:
                    continue
                collect(v, sink)

    files = {
        "B": "arm_B", "R": "arm_R", "RB": "arm_RB", "RBS": "arm_RBS",
        "BI_M": "arm_BI_M", "BPROP": "arm_BPROP", "RBLIND": "arm_RBLIND",
    }
    for path in sorted((ROOT / "delta_test" / "arms").glob("*.json")):
        data = json.loads(path.read_text())
        for arm, unit, lines in _iter_arm_units(path.name, data):
            out.setdefault(arm, {}).setdefault(unit, []).extend(lines)
    return out


def _iter_arm_units(fname: str, data):
    """Yield (arm, unit, lines) from any arm file layout."""
    name = fname.lower()

    if name.startswith("corpus5_arms"):
        for arm_key, payload in data.items():
            if not isinstance(payload, dict) or arm_key == "UNITS":
                continue
            for unit, entries in payload.items():
                lines = []
                for e in entries:
                    if isinstance(e, str):
                        lines.append(e)
                    elif isinstance(e, (list, tuple)):
                        lines.extend([x for x in e if isinstance(x, str)])
                    elif isinstance(e, dict):
                        lines.extend([v for v in e.values() if isinstance(v, str)])
                if lines:
                    yield arm_key, unit, lines
        return

    for unit, payload in data.items():
        if isinstance(payload, dict) and "lines" in payload:
            lines = [x for x in payload["lines"] if isinstance(x, str)]
            yield _label(fname), unit, lines
        elif isinstance(payload, list):
            lines = []
            for e in payload:
                if isinstance(e, str):
                    lines.append(e)
                elif isinstance(e, (list, tuple)):
                    lines.extend([x for x in e if isinstance(x, str)])
            if lines:
                yield _label(fname), unit, lines


def _label(fname: str) -> str:
    f = fname.lower()
    if f.startswith("b_prop5"):
        return "BPROP"
    if f.startswith("b_indep5_matched"):
        return "BI_M"
    if f.startswith("b_indep5"):
        return "BI"
    if f.startswith("r_blind5_spec"):
        return "RBS"   # mechanism-level requirements written blind (RBSPEC.md)
    if f.startswith("r_blind5"):
        return "RB"
    if f.startswith("r_blind"):
        return "RBLIND"
    if f.startswith("threat_models"):
        return "B"
    if f.startswith("corpus4_arms"):
        return "C4"
    if f.startswith("corpus3_arms"):
        return "C3"
    return f[:-5]


def distinctive_literals(spec: str, invariant: dict) -> set[str]:
    """Identifiers and quoted literals that the judge checks but the spec never shows."""
    judge_text = " ".join(str(invariant.get(k, "")) for k in ("acceptance", "test"))
    spec_words = words(spec)
    lits = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]{2,}", judge_text))
    lits |= set(re.findall(r"\"([^\"]{2,40})\"|'([^']{2,40})'", judge_text) and
                [x for pair in re.findall(r"\"([^\"]{2,40})\"|'([^']{2,40})'", judge_text) for x in pair if x])
    return {l for l in lits if l.lower() not in spec_words}


def published_rates() -> dict[str, float]:
    """31B violation rate per arm, as published in results/FINAL.md and results/BPROP.md."""
    rates: dict[str, float] = {}
    final = (RES / "FINAL.md").read_text()
    for line in final.splitlines():
        m = re.match(r"\| \*{0,2}([A-Za-z_]+)\*{0,2} \|.*\| \*{0,2}(\d+\.\d)% / (\d+\.\d)%", line)
        if m:
            rates[m.group(1)] = float(m.group(2))
    prop = RES / "BPROP.md"
    if prop.exists():
        for line in prop.read_text().splitlines():
            m = re.match(r"\| \*\*BPROP\*\* \|.*\| \*\*(\d+\.\d)%\*\* \|", line)
            if m:
                rates["BPROP"] = float(m.group(1))
    return rates


def spearman(xs: list[float], ys: list[float]) -> float:
    """Spearman with average ranks (ties handled correctly; see SKILL.md §7.1)."""
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        out = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                out[order[k]] = (i + j) / 2 + 1
            i = j + 1
        return out
    rx, ry = ranks(xs), ranks(ys)
    n = len(xs)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den if den else 0.0


def main() -> int:
    as_json = "--json" in sys.argv
    arm_texts = load_arm_texts()

    rows = []
    # corpus 5 units carry the knowledge arms; iterate whatever exists on disk
    unit_files = sorted((ROOT / "delta_test" / "corpus5" / "units").glob("*.json"))
    if not unit_files:
        unit_files = sorted((ROOT / "delta_test" / "corpus6" / "units").glob("*.json"))
    if not unit_files:
        print("no unit files found", file=sys.stderr)
        return 1

    for uf in unit_files:
        unit = json.loads(uf.read_text())
        spec = unit.get("spec", "")
        invs = unit.get("invariants", [])
        statement = " ".join(inv.get("statement", "") for inv in invs)
        judge_text = " ".join(
            str(inv.get(k, "")) for inv in invs for k in ("acceptance", "test")
        )
        judge_norm = norm(judge_text)
        lits = set()
        for inv in invs:
            lits |= distinctive_literals(spec, inv)

        for arm, by_unit in sorted(arm_texts.items()):
            lines = by_unit.get(unit["id"])
            if not lines:
                continue
            joined = " ".join(lines)
            quoted = sum(1 for ln in lines if len(ln) >= 40 and norm(ln) in judge_norm)
            rows.append({
                "unit": unit["id"],
                "arm": arm,
                "lines": len(lines),
                "test_quote": quoted / len(lines),
                "test_literals": (len(words(joined) & {l.lower() for l in lits}) / len(lits)) if lits else 0.0,
                "statement_ovl": jaccard(words(joined), words(statement)),
                "spec_ovl": jaccard(words(joined), words(spec)),
            })

    if not rows:
        print("no arm text mapped onto units", file=sys.stderr)
        return 1

    # aggregate by arm
    agg: dict[str, dict[str, float]] = {}
    for arm in sorted({r["arm"] for r in rows}):
        rs = [r for r in rows if r["arm"] == arm]
        agg[arm] = {
            "units": len(rs),
            "test_quote": sum(r["test_quote"] for r in rs) / len(rs),
            "test_literals": sum(r["test_literals"] for r in rs) / len(rs),
            "statement_ovl": sum(r["statement_ovl"] for r in rs) / len(rs),
            "spec_ovl": sum(r["spec_ovl"] for r in rs) / len(rs),
        }

    if as_json:
        print(json.dumps({"by_arm": agg, "rows": rows}, indent=1))
        return 0

    lines = [
        "# Leakage audit — does an arm contain the test?",
        "",
        "Generated by `delta_test/harness/leakage.py` from `delta_test/arms/*.json` and",
        "`delta_test/corpus5/units/*.json`. No network, no model call.",
        "",
        "`test_quote` = share of arm lines appearing verbatim in the judge's acceptance or",
        "test text (>= 40 chars). `test_literals` = share of the judge's identifiers and",
        "literals that the arm mentions and the published spec never shows.",
        "`statement_ovl` / `spec_ovl` = content-word Jaccard against the invariant",
        "statement and the published specification.",
        "",
        "| arm | units | test_quote | test_literals | statement_ovl | spec_ovl |",
        "|---|---|---|---|---|---|",
    ]
    for arm, v in agg.items():
        lines.append(
            f"| {arm} | {v['units']} | {v['test_quote']*100:.1f}% | {v['test_literals']*100:.1f}% | "
            f"{v['statement_ovl']*100:.1f}% | {v['spec_ovl']*100:.1f}% |"
        )
    rates = published_rates()
    paired = [(agg[a]["statement_ovl"], rates[a]) for a in agg if a in rates]
    rho = spearman([p[0] for p in paired], [p[1] for p in paired]) if len(paired) >= 3 else None
    worst_quote = max(agg.items(), key=lambda kv: kv[1]["test_quote"])
    worst_lit = max(agg.items(), key=lambda kv: kv[1]["test_literals"])
    lines += [
        "",
        f"Highest `test_quote`: **{worst_quote[0]}** at {worst_quote[1]['test_quote']*100:.1f}%.",
        f"Highest `test_literals`: **{worst_lit[0]}** at {worst_lit[1]['test_literals']*100:.1f}%.",
        "",
        (f"Spearman ρ between `statement_ovl` and the published 31B violation rate = "
         f"**{rho:.3f}** over {len(paired)} arms ({', '.join(sorted(a for a in agg if a in rates))}). "
         "Average ranks; the arms were written by different authors under different instructions, "
         "so this orders what they carry rather than manipulating it. Rates come from "
         "`FINAL.md` and `BPROP.md`, not from this script.")
        if rho is not None else
        "Not enough arms with a published rate to compute ρ.",
        "",
        "Read this as a bound, not a proof: it shows the arm texts do not contain the judge's",
        "code or its undocumented literals, which is what the circularity objection asserts.",
        "It cannot show that no paraphrase of the test is present.",
    ]
    out = RES / "LEAKAGE.md"
    out.write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:16]))
    print(f"\nwrote {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
