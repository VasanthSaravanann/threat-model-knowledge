#!/usr/bin/env python3
"""C1: apply the SKILL.md §7.1 scoring gate to the corpus it was derived from.

Two questions, both falsifiable:

  Q1  Does every member of the winning corpus score >= 70, as §7.1 claims a
      winner must? (If yes, the threshold is not discriminative: it passes
      everything and therefore ranks nothing.)
  Q2  Does the §7.1 total reproduce the tier ordering §1.4 assigns by hand?
      (Tier A = 5 papers, B = 4, C = 3, paper 6 unassigned.)

Plus an objective component: for every measured indicator, an exact
permutation test of tier A vs tier C. n is tiny (5 vs 3), so the honest
expectation is low power — the point is to report which indicators move in
the claimed direction and which do not, rather than to pretend to a verdict.

Run: /tmp/pdfenv2/bin/python _measure/score.py
Writes _measure/score.json and _measure/SCORING_REPORT.md
"""
import itertools
import json
import re
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent

# §1.4's hand assignment. Paper 6 is absent from that list (documented defect).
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
    "Robust unlearning (bioweapons)": None,
}

# §23.1 measured page position (fraction of length) of the decisive number.
TTE = {
    "Replay test for collusion": 0.04,
    "Temporal coherence economics": 0.07,
    "Self-preference steering vector": 0.13,
    "K-12 AI policy memo": 0.33,
    "Sandbag detection via noise": 0.33,
    "AutoSteer (SAE+RL steering)": 0.38,
    "AntiMidas startup": 0.50,
    "CoT attacks overseers": 0.64,
    "AI Alignment Graph tool": 0.67,
    "Robust unlearning (bioweapons)": 0.83,
    "Minecraft Diamond Maximizer": 1.0,   # none: penalty position
    "DarkForest startup": 1.0,
    "SCAM deepfake demo": 1.0,
}

FLAGS = {
    "honest": r"\bhonest\b|\bcontrol condition\b|\bnegative control\b",
    "positive_ctl": r"instructed|positive control|known[- ]positive|ground[- ]truth pair",
    "fpr": r"false alarm|false[- ]positive|\bFPR\b|type i error",
    "interval": r"confidence interval|\bCI\b|Wilson|bootstrap|\bp\s*[<=]\s*0?\.\d",
    "prereg": r"pre-?regist",
    "deviation": r"\bdeviation",
    "limitation": r"limitation",
    "cost": r"\$\d|\bcost\b|\bspend\b|api call",
    "link": r"github\.com|gitlab|colab|https?://\S*(demo|app|vercel|netlify|streamlit)|huggingface\.co",
    "prompt": r"prompt",
    "dualuse": r"dual[- ]use|ethic",
    "stake": r"\blaw\b|\blegal\b|antitrust|statute|funding|Title [IV]+\b|patient|student|regulat|labour|labor market",
    "user": r"\bauditor\b|\bdistrict\b|platform admin|\bregulator\b|\bdeveloper\b|\bteacher\b|\bschool\b",
    "guarantee": r"\bproposition\b|\btheorem\b|\blemma\b|\bguarantee|\bvalid at any\b|exact within",
    "rival": r"\bunlike\b|\bdiffers from\b|\bneither\b|\bin contrast\b|\bwhereas\b",
    "track": r"\btrack\b",
    "qnum": r"\bquestion\s*[0-9]|\bq[0-9]\.[0-9]|[0-9]\.[0-9]\s+of the brief|brief'?s question",
    "falsify": r"falsif|cannot see|does not establish|blind spot",
    "novel_self": r"\bnovel\b",
    "cites": r"arXiv:|doi:|et al\.",
}
COMPILED = {k: re.compile(v, re.I) for k, v in FLAGS.items()}


def load_text(name):
    """Match a _metrics name to its extracted text by best overlap of title words."""
    m = json.load(open(ROOT / "_corpus" / "text" / "_meta.json"))
    metrics = json.load(open(ROOT / "_corpus" / "text" / "_metrics.json"))
    files = list((ROOT / "_corpus" / "text").glob("*.txt"))
    best, best_score = None, -1
    key = set(re.findall(r"[a-z]{4,}", name.lower()))
    for f in files:
        head = f.read_text(errors="ignore")[:8000].lower()
        sc = sum(1 for w in key if w in head)
        if sc > best_score:
            best, best_score = f, sc
    return best, metrics, m


def feature_row(name, measure):
    f, metrics, meta = load_text(name)
    txt = f.read_text(errors="ignore")
    lo = txt.lower()
    flags = {k: int(bool(rx.search(txt))) for k, rx in COMPILED.items()}
    mm = next(x for x in metrics if x["name"] == name)
    return dict(
        name=name,
        words=mm["words"],
        abstract=mm["abs"],
        pages=measure["pages"],
        tables=measure["n_distinct_tables"],
        table_rows=measure["total_table_rows"],
        figs=measure["n_distinct_figs"],
        raster=measure["raster"],
        drawings=measure["drawings"],
        median_sentence=measure["median_sentence"],
        numerals_per_1k=measure["numerals_per_1k"],
        refs=mm["refs"],
        tte=TTE[name],
        tier=TIER[name],
        **flags,
    )


# ---------- §7.1 rubric, rules written down so the score is auditable --------
def score_71(r):
    d = {}

    # Problem & framing /15: stake, concrete world, named user, decision
    d["framing"] = 4 * r["stake"] + 4 * r["user"] + 3 * r["track"] + 4 * (r["tte"] <= 0.25)
    # Gap precision /15: a quantified incumbent failure, a species, a falsifier
    num_gap = bool(r["fpr"] and r["honest"])
    d["gap"] = 7 * num_gap + 4 * r["falsify"] + 2 * r["rival"] + 2 * (r["abstract"] > 0)
    # Novelty delta /15: a property, a concession, a named rival, no bare "novel"
    # NOTE: parentheses matter. `r["tables"] > 0 + r["figs"] > 0` parses as a
    # chained comparison and silently scores a different rule.
    d["novelty"] = 6 * r["guarantee"] + 4 * r["rival"] \
        + 3 * ((r["tables"] > 0) + (r["figs"] > 0)) \
        - 3 * (r["novel_self"] and not r["rival"])
    # Evidence /20: honest + positive controls, matched rate, n, intervals
    d["evidence"] = 5 * r["honest"] + 4 * r["positive_ctl"] + 4 * r["fpr"] \
        + 3 * (r["tables"] >= 1) + 2 * r["interval"] + 2 * (r["words"] > 1500)
    # Honesty /10: limits, deviations/pre-registration, dual use, falsifier
    d["honesty"] = 3 * r["limitation"] + 3 * (r["deviation"] or r["prereg"]) \
        + 2 * r["dualuse"] + 2 * r["falsify"]
    # Artifact /10: link, prompts, reproducibility surface
    d["artifact"] = 5 * r["link"] + 3 * r["prompt"] + 2 * r["cost"]
    # Presentation /10: decisive number early, tables, figures, references
    d["presentation"] = 3 * (r["tte"] <= 0.35) + 2 * (r["tables"] >= 1) \
        + 2 * (r["figs"] >= 1) + 2 * (r["refs"] >= 5) + 1 * (r["median_sentence"] <= 20)
    # Track alignment /5
    d["track"] = 3 * r["track"] + 2 * r["qnum"]

    caps = dict(framing=15, gap=15, novelty=15, evidence=20,
                honesty=10, artifact=10, presentation=10, track=5)
    d = {k: max(0, min(v, caps[k])) for k, v in d.items()}
    d["total"] = sum(d.values())
    return d


# ---------- exact permutation test, A vs C --------------------------------
INDICATORS = ["numerals_per_1k", "median_sentence", "tables", "figs", "raster",
              "drawings", "words", "pages", "refs", "tte"]


def perm_test(rows, key, hi_is_good=True):
    a = [r[key] for r in rows if r["tier"] == "A"]
    c = [r[key] for r in rows if r["tier"] == "C"]
    if not a or not c:
        return None
    pool = a + c
    obs = statistics.mean(a) - statistics.mean(c)
    cnt, tot = 0, 0
    idx = range(len(pool))
    for combo in itertools.combinations(idx, len(a)):
        pick = set(combo)
        ma = statistics.mean([pool[i] for i in pick])
        mc = statistics.mean([pool[i] for i in idx if i not in pick])
        d = ma - mc
        tot += 1
        if (d >= obs - 1e-12) if hi_is_good else (d <= obs + 1e-12):
            cnt += 1
    return dict(mean_A=round(statistics.mean(a), 2), mean_C=round(statistics.mean(c), 2),
                diff=round(obs, 2), p_one_sided=round(cnt / tot, 4), n_comparisons=tot,
                direction_ok=(obs > 0) == hi_is_good)


def main():
    m = json.load(open(HERE / "measure.json"))
    metrics = json.load(open(ROOT / "_corpus" / "text" / "_metrics.json"))
    meta = json.load(open(ROOT / "_corpus" / "text" / "_meta.json"))
    assert len(metrics) == len(meta) == len(m["papers"]), "corpus length mismatch"
    # _meta, _metrics and measure.json share the same on-disk order; verify it
    # by pages so a silent reorder cannot corrupt the join.
    for mm, me, p in zip(metrics, meta, m["papers"]):
        assert p["pages"] == me["pages"], (p["slug"], p["pages"], me["pages"])
    rows = [feature_row(mm["name"], p) for mm, p in zip(metrics, m["papers"])]

    scored = []
    for r in rows:
        s = score_71(r)
        scored.append({**r, **s})
    scored.sort(key=lambda x: -x["total"])

    print(f"{'paper':38} {'tier':5} {'total':6} evid hon nov gap art pres")
    for r in scored:
        print(f"{r['name'][:38]:38} {str(r['tier']):5} {r['total']:6} "
              f"{r['evidence']:5} {r['honesty']:3} {r['novelty']:3} {r['gap']:3} "
              f"{r['artifact']:3} {r['presentation']:4}")

    q1 = [r for r in scored if r["total"] >= 70]
    print(f"\nQ1: {len(q1)}/{len(scored)} score >= 70 (threshold passes everything "
          f"if this equals {len(scored)})")

    def tier_rank(t):
        return {"A": 3, "B": 2, "C": 1}.get(t, None)

    paired = [r for r in scored if r["tier"]]
    order = {r["name"]: i for i, r in enumerate(paired)}
    # Spearman between §7.1 total and §1.4 tier
    def spearman(xs, ys):
        n = len(xs)
        rx = {v: i for i, v in enumerate(sorted(xs))}
        ry = {v: i for i, v in enumerate(sorted(ys))}
        dx = [rx[v] for v in xs]
        dy = [ry[v] for v in ys]
        mx, my = statistics.mean(dx), statistics.mean(dy)
        num = sum((a - mx) * (b - my) for a, b in zip(dx, dy))
        den = (sum((a - mx) ** 2 for a in dx) * sum((b - my) ** 2 for b in dy)) ** 0.5
        return round(num / den, 3) if den else 0.0

    rho = spearman([r["total"] for r in paired],
                   [tier_rank(r["tier"]) for r in paired])
    print(f"Q2: Spearman(total, tier) = {rho} on {len(paired)} papers")

    print("\nIndicator separation, tier A (n=5) vs tier C (n=3), exact permutation:")
    tests = {}
    for k in INDICATORS:
        hi = k != "median_sentence" and k != "tte" and k != "raster"
        res = perm_test(scored, k, hi_is_good=hi)
        if res:
            tests[k] = res
            print(f"  {k:18} A={res['mean_A']:>7} C={res['mean_C']:>7} "
                  f"diff={res['diff']:>8} p={res['p_one_sided']:.3f} "
                  f"{'ok' if res['direction_ok'] else 'WRONG DIRECTION'}")

    (HERE / "score.json").write_text(json.dumps(
        dict(scored=scored, spearman_rho=rho, n_above_70=len(q1),
             n_papers=len(scored), indicator_tests=tests), indent=1))
    print("\nwrote", HERE / "score.json")


if __name__ == "__main__":
    main()
