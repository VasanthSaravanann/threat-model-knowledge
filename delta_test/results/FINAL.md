# Consolidated results — six corpora, one surviving claim

| corpus | directory | new units | accepted | runs | role |
|---|---|---|---|---|---|
| 0 pilot | `runs/` | — (re-reads 8 of corpus 1) | — | 68 | superseded by corpus 1; one model, 3B local |
| 1 discovery | `runs2/` | 12 | 12/12 | 1,212 | exploratory |
| 2 confirmation | `runs3/` | 12 | 12/12 | 504 | pre-specified (H1 failed) |
| 3 Adaption-authored | `runs4/` | 12 | 6/12 | 120 | yield + spec leakage |
| 4 boundary | `runs5/` | 8 | 8/8 | 160 | conditional (tie) |
| 5 blind requirements | `runs6/` | — (re-reads 24 from corpora 1–2) | — | 288 | specificity, information test |
| 6 confirmatory + 6b/6c/6d | `runs7/` | 10 | 10/10 | 480 | **pre-specified, 3 claims**; blind-specificity 6b, independent analyst 6c, knowledge gradient 6d |
| **total** | | **54** | **48/54** | **2,832** | |

**How to check this table.** Every row's run count is the number of `.json` records in that
directory (`ls delta_test/results/runs*/*.json | wc -l`), and the column sums to the total:
68 + 1,212 + 504 + 120 + 160 + 288 + 480 = 2,832. The `new units` column counts contracts,
not runs, so the reused-unit corpora (0, 5) contribute zero and the column sums to 54, of
which 48 were admitted. An earlier version of this table split corpus 6 into four rows
(6/6b/6c/6d) with analysis subsets — 1,199, 281, 475 — that did not sum to its own total;
those subsets came from per-stage reports, and the counts here are the ones that reconcile.

Counted from the run records rather than from the plan: **17 arm identifiers** appear across 2,832 runs (15 arm-text files in `../arms/`; some arms are rendered inline), and **10 implementer identifiers** were used (nine across the discovery corpora, two gemma variants — 31B and 26B — for the later corpora). The headline contrasts below all hold one implementer fixed, and are checked on both gemma sizes.

## The claim

**Specificity is necessary; register is not; coverage-by-similarity is not protection.**

| arm | what its text encodes | violations (31B / 26B) |
|---|---|---|
| A | nothing | 40.0% / 42.2% |
| RB | generic categories, blind | 43.3% / 43.3% |
| **RBS** | **exact mechanisms, blind** | **38.9% / 44.0%** |
| B | mechanisms, by the author who defined the invariants | **20.0% / 16.7%** |
| R | derived from the hidden invariant | **20.0% / 17.8%** |
| **BI** | independent STRIDE, blind, **unmatched length** | 51.1% / 60.5% |
| **BI_M** | independent STRIDE, blind, **length-matched** | **34.4% / 40.0%** |

**The effect is a dose-response in knowledge (40.0 / 43.3 / 38.9 / 34.4 / 27.8 / 20.0%).** Blind artefacts recover about half the benefit when they carry the property statement, and nothing when they do not. Only knowledge of the measured property works. Six blind artefacts - generic requirements, mechanism-level requirements, and independent threat models at two lengths - are inert (34.4-44.0% vs a 40.0% baseline). Only B (author's) and R (from the acceptance sentence) halve. BI's apparent harm was a 3.9x prompt-length artefact, now retracted: A - BI_M = +0.17 and +0.07, both null.

**The ingredient is knowledge of the property being measured**, not the register and not precise phrasing. Two blind arms, one generic and one explicitly mechanism-level, are both inert; the two arms that encode the measured failure mode both halve violations.

Within-run mechanism test (all runs, all corpora, each invariant scored as named/unnamed by cosine ≥ 0.60):

| arm | on invariants it named | on invariants it did not |
|---|---|---|
| B | **3.9%** | — |
| R | 5.4% | 8.3% |
| RB | **18.0%** | **60.0%** |

At equal measured coverage, generic lines fail **4.6×** more often than mechanism-level ones.

The nominal-coverage figure, derived from the counts in that table: the `RB` list names **150 of the 180** invariant outcomes it faces (**83.3%**), and 27 of those 150 still fail (**18.0%**). `grep -n "150/180" delta_test/results/FINAL.md` is the check.

## Cost per prevented violation (31B)

| arm | tokens |
|---|---|
| **R specific** | **326** |
| B threat list | 832 |
| E checklist | 1,475 |
| RB blind | nothing prevented |

## Reported as failed

| finding | outcome |
|---|---|
| threat-model effect (pre-specified, corpus 2) | failed, Holm 0.487 |
| C3: specific beats threat list (corpus 6) | **not replicated**, exact tie |
| C2: specific requirements significant | direction on both (p 0.12 / 0.062), **not significant after Holm** |
| RB_spec: mechanism-level blind requirements | **failed** — 38.9%/44.0% vs 40.0%/42.2% baseline |
| boundary corpus anticipation | tie |
| corpus 3 replication | void — 10/12 specs state the property |
| independent analyst reproduces B | **no** — BI is worse than baseline (51.1% / 60.5%) |

## Measurement contributions

1. Hidden-invariant instrument, 48/54 units admissible, **96/96 checks pass** (`harness/verify.py`).
2. **Spec-leakage rule**: 10/12 generated specs absorb the invariant; forbid security content in generation prompts.
3. **Verifiable-unit yield** 6/12 machine-authored, 2/12 references wrong about their own invariant.
4. **Similarity-coverage is not protection** (3.9% vs 18.0% at equal nominal coverage).
5. **Reliability trade**: functional pass falls 100→92→60→20 across models while security per working module rises.
6. **Estimand sensitivity**: ITT vs per-protocol inverts the ranking of two LLM threat models.
7. **Scoring reliability** κ 0.85–1.00 against two independent judges, 2/48 disagreements in the dangerous direction; the per-arm table is `IRR.md`, and the judge itself is re-checked by `../harness/verify.py`.

## Cost

2,619 runs · ~3.4M output tokens · **1 of 1,483 credits** · 0 × 429 after the shared limiter · ~7 h wall clock across the session.
