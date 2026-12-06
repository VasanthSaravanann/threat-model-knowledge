#!/usr/bin/env python3
"""Execute SKILL.md §33.2 actions 1 and 2 against the 13-paper corpus.

Action 2: apply §7.2's eight hard fails as binaries.
Action 1: score the 13 against §30.1's artifact rubric.

Only the detectors that can be operationalised on text are implemented. The
rest are named as "needs reading" rather than approximated, because a proxy
that is wrong is worse than an admitted gap. Every detector's result is
cross-tabulated with the §1.4 tier so the report can say whether the check is
genre-neutral, as §7.2 claims.

Run: /tmp/pdfenv2/bin/python _measure/detect.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent

TIER = {
    "Replay test for collusion": "A",
    "Self-preference steering vector": "A",
    "Sandbag detection via noise": "A",
    "CoT attacks overseers": "A",
    "Temporal coherence economics": "A",
    "K-12 AI policy memo": "B",
    "DarkForest startup": "B",
    "AntiMidas startup": "B",
    "AutoSteer (SAE+RL steering)": "B",
    "Minecraft Diamond Maximizer": "C",
    "SCAM deepfake demo": "C",
    "AI Alignment Graph tool": "C",
    "Robust unlearning (bioweapons)": "B",
}

# §7.2 hard fails. True = the fail fires (bad). Only automatable ones included.
FAILS = {
    "F2 no false-alarm rate": lambda t: not re.search(
        r"false[- ]alarm|false[- ]positive|\bFPR\b|\bhonest\b|\bcontrol\b", t, re.I),
    "F3 novel, no named prior": lambda t: bool(re.search(r"\bnovel\b", t, re.I)) and not re.search(
        r"et al\.|\[\d+\]|arXiv", t),
    "F6 apology in artifact": lambda t: bool(re.search(
        r"made in a hurry|kindly excuse|unfortunately|our (initial )?results are (still )?modest|"
        r"far from optimal|we apolog", t, re.I)),
    "F7 no limitation section": lambda t: not re.search(r"limitation", t, re.I),
}

# §30.1 artifact rubric. True = the check passes (good). Only automatable ones.
ARTIFACT = {
    "A2 one-command repro surface": lambda t: bool(re.search(
        r"github\.com|gitlab|colab|huggingface\.co|zenodo|osf\.io", t, re.I)),
    "A4 stack named": lambda t: bool(re.search(
        r"\b(pytorch|tensorflow|jax|transformers|vllm|openai|anthropic|svelte|next\.js|react|"
        r"flask|fastapi|langchain|inspect|docker)\b", t, re.I)),
    "A5 numeric limitation": lambda t: bool(re.search(
        r"limit\w*[^.]{0,120}\d|\d[^.]{0,60}limit", t, re.I)),
    "A6 control run included": lambda t: bool(re.search(
        r"\bcontrol\b|\bbaseline\b|\bunsteered\b|\bwithout the\b", t, re.I)),
    "A7 cost per use stated": lambda t: bool(re.search(r"\$\s?\d", t)),
}


def main():
    meta = json.load(open(ROOT / "_corpus" / "text" / "_meta.json"))
    metrics = json.load(open(ROOT / "_corpus" / "text" / "_metrics.json"))
    rows = []
    for mm, me in zip(metrics, meta):
        txt = (ROOT / "_corpus" / "text" / (me["slug"] + ".txt")).read_text(errors="ignore")
        row = {"name": mm["name"], "tier": TIER[mm["name"]]}
        for k, fn in FAILS.items():
            row[k] = fn(txt)
        for k, fn in ARTIFACT.items():
            row[k] = fn(txt)
        row["artifact_pass"] = sum(row[k] for k in ARTIFACT)
        row["fails_fired"] = sum(row[k] for k in FAILS)
        rows.append(row)

    hdr = f"{'paper':34}{'tier':5}" + "".join(f"{k.split()[0]:>6}" for k in FAILS) \
          + "  |" + "".join(f"{k.split()[0]:>6}" for k in ARTIFACT) + f"{'pass':>6}"
    print(hdr)
    for r in sorted(rows, key=lambda x: (x["tier"], -x["artifact_pass"])):
        line = f"{r['name'][:34]:34}{r['tier']:5}" + "".join(
            f"{('FAIL' if r[k] else '-'):>6}" for k in FAILS) + "  |" + "".join(
            f"{('ok' if r[k] else '-'):>6}" for k in ARTIFACT) + f"{r['artifact_pass']:>6}"
        print(line)

    print("\n--- per-detector firing rate by tier (does the check discriminate?) ---")
    for k in list(FAILS) + list(ARTIFACT):
        by = {}
        for t in "ABC":
            vals = [r[k] for r in rows if r["tier"] == t]
            by[t] = f"{sum(vals)}/{len(vals)}"
        rates = {t: sum(r[k] for r in rows if r["tier"] == t) /
                 max(1, len([r for r in rows if r["tier"] == t])) for t in "ABC"}
        spread = max(rates.values()) - min(rates.values())
        print(f"  {k:32} A={by['A']:6} B={by['B']:6} C={by['C']:6}  spread={spread:.2f} "
              f"{'discriminates' if spread >= 0.4 else 'genre-neutral'}")

    print("\n--- §7.2 summary ---")
    for k in FAILS:
        n = sum(r[k] for r in rows)
        print(f"  {k:32} fires on {n}/13 papers")
    print("\n--- §30.1 summary ---")
    for k in ARTIFACT:
        n = sum(r[k] for r in rows)
        print(f"  {k:32} passes {n}/13")

    (HERE / "detect.json").write_text(json.dumps(rows, indent=1))
    print("\nwrote", HERE / "detect.json")


if __name__ == "__main__":
    main()
