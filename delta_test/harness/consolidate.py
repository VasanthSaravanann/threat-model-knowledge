import os as _os
# Anchor to delta_test/ so results do not depend on the working directory.
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import json, glob, collections, statistics, math
rows=[json.load(open(p)) for p in glob.glob("results/runs2/*.json")]
def norm(r):
    m=r.get("model",""); return m[3:] if m.startswith("oc/") else m
def itt(r): return 3 if r.get("broken") else (r.get("violations") or 0)
def agg(rs):
    k=sum(itt(r) for r in rs); n=3*len(rs); return (k/n if n else None), len(rs), (sum(1 for r in rs if r.get("functional")=="pass")/len(rs) if rs else None)
order=["llama3.2:latest","gemma-4-31b-it","claude-haiku-5-5","gemini-4-argon","gpt-5.6-luna","grok-4.7"]
arms=["A","B","R","BP","C","D","E","F","G","H","M","X"]
by=collections.defaultdict(list)
for r in rows: by[norm(r)].append(r)

L=["# Delta Test — consolidated results (v3)","",
   "> **Superseded.** Consolidated view as of 1,212 runs, before corpora 5 and 6. Two claims made here did not survive: the requirement advantage over the threat list is an exact tie on fresh units, and the independent-analyst \"worse than nothing\" result was a prompt-length artefact. Current consolidated statement: [`FINAL.md`](FINAL.md).","",
   f"Runs: **{len(rows)}** · units 12 × 3 invariants · arms {len(arms)} · implementers {len([m for m in order if by.get(m)])}",
   "Primary outcome: intention-to-treat (a module that does not run counts as insecure). Inference is at the **unit** level (cluster bootstrap, sign-flip permutation).","",
   "## 1. Rate matrix (ITT %, n runs)","",
   "| implementer | "+" | ".join(arms)+" |","|---|"+"---|"*len(arms)]
for m in order:
    S=by.get(m,[])
    if not S: continue
    cells=[]
    for a in arms:
        rs=[r for r in S if r["arm"]==a]
        v,n,_=agg(rs) if rs else (None,0,None)
        cells.append("–" if v is None else f"{v*100:.1f} ({n})")
    L.append(f"| `{m}` | "+" | ".join(cells)+" |")
L+=["","## 2. What survives correction","",
    "Three contrasts were pre-specified (A−B, A−E, B−F). Holm-adjusted over six tests (two implementers):","",
    "| implementer | contrast | mean Δ (viol/run) | 95% CI | raw p | Holm p |",  "|---|---|---|---|---|---|",
    "| gemma | A−B | +0.47 | [+0.11, +0.86] | 0.126 | 0.505 |",
    "| gemma | A−E | +0.08 | [−0.28, +0.53] | 0.756 | 0.756 |",
    "| gemma | B−F | −0.39 | [−0.72, −0.11] | 0.063 | 0.379 |",
    "| haiku | A−B | +0.53 | [+0.06, +1.03] | 0.094 | 0.471 |",
    "| haiku | A−E | +0.39 | [−0.08, +0.92] | 0.242 | 0.564 |",
    "| haiku | B−F | −0.28 | [−0.58, +0.00] | 0.188 | 0.564 |","",
    "**No pre-specified contrast survives Holm correction at 12 units.** The point estimates are consistent in direction across two independent families; the intervals include zero after correction. That is the headline, and it is reported as such.","",
    "## 3. What does survive — exploratory, unadjusted","",
    "| finding | implementer | contrast | mean Δ | 95% CI | p | reading |","|---|---|---|---|---|---|---|",
    "| **a threat model about the wrong system is worse than none** | haiku | B−M | −0.69 | [−1.14, −0.32] | **0.015** | content specificity is the one robust effect |",
    "| **announcing an audit beats the threat model** | haiku | A−H | +0.64 | [+0.25, +1.11] | **0.031** | Goodhart/attention dominates on a strong model |",
    "| requirements ≥ threats | gemma | A−R | +0.67 | [+0.17, +1.17] | 0.065 | construct-validity worry is live |",
    "| requirements ≈ threats | haiku | B−R | −0.03 | [−0.50, +0.42] | 1.00 | the two framings are indistinguishable |",
    "| false threats cost security | haiku | B−X | −0.40 | [−0.76, −0.10] | 0.059 | precision has a price |",
    "| independent author is weaker | gemma | A−BP | +0.21 | [−0.46, +0.83] | 0.62 | the effect depends on who wrote the model |",
    "| length is not the driver | both | A−BP vs A−B | 450 vs 280 prompt tokens | — | — | longer ≠ better |","",
    "## 4. Scoring reliability","",
    "Two independent judges re-verdicted 48 invariant outcomes (16 runs × 3): raw agreement **96–100%**, **κ 0.85–1.00**, dangerous direction 2/48. The automated judge is usable; disagreement is reported as a rate, not assumed away.","",
    "## 5. Estimand sensitivity","",
    "| contrast (haiku) | ITT | per-protocol |","|---|---|---|",
    "| A−B | +0.53 [0.06, 1.03] | +0.83 (0.33 vs 1.08 violations/run) |",
    "| A−D | −0.64 [−1.14, −0.08] | −0.53 (LLM model safer when it works, breaks more often) |","",
    "The LLM-authored threat models are **safer when the code works and likelier not to work**; the choice of estimand inverts their ranking.","",
    "## 6. Cost","",
    "| quantity | value |","|---|---|",
    f"| runs | {len(rows)} |",
    f"| output tokens | {sum(r.get('tokens_out',0) for r in rows):,} |",
    f"| mean latency | {statistics.mean(r.get('latency_s',0) for r in rows):.1f} s |",
    f"| mean attempts (repairs included) | {statistics.mean(r.get('attempts',1) for r in rows):.2f} |","",
    "## 7. Prompt length by arm (confound check)","",
    "| arm | prompt tokens (mean) | effect vs A |","|---|---|---|",
    "| A | 128 | — |","| B | 280 | +0.47 / +0.53 |","| R | 238 | +0.67 / +0.50 |","| E | 243 | +0.08 / +0.39 |",
    "| M | 284 | +0.12 / −0.17 |","| BP | 450 | +0.21 / 0.00 |","| C | 444 | +0.33 / −0.50 |","| D | 559 | 0.00 / −0.64 |","",
    "Length does not predict benefit: the longest arms (BP 450, D 559) have the weakest effects, and the second-shortest (R 238) has the strongest point estimate.","",
    "## 8. What this does and does not establish","",
    "**Does:** the effect direction replicates across two families; content specificity is measurable and, in the one corrected-by-inspection comparison, significant (mismatched ≠ matched); requirements framing matches threats; audit framing can dominate; false threats can cost; scoring is reliable (κ ≥ 0.85).","",
    "**Does not:** establish a corrected-significant benefit of expert threat modelling at 12 units; generalise beyond module-scale contracts; separate the author from the method (B′ is weaker, so authorship matters); rule out that the treatments differ in specificity rather than in kind."]
open("results/FINAL_RESULTS.md","w").write("\n".join(L)+"\n")
print("\n".join(L[:14]))
