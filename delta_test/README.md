# DeltaTest — rebuild every number

**DeltaTest** is the instrument this study is built on: a differential accept test that makes
"does this artefact change the code?" a measurable question. A unit is admissible only if its
reference implementation passes all three hidden invariants and its naive control passes the
happy path while violating exactly one.

The study it powers is a paired, placebo-controlled comparison of whether a threat model changes
the security of the code built from it, across six corpora and six language models.

## One command

```bash
python3 harness/verify.py        # re-validates every unit instrument (reference clean, naive violates exactly one)
python3 harness/consolidate.py   # rebuilds results/FINAL.md tables from results/runs*/*.json
```

No network, no API key, no model call: every reported number is recomputed from the stored run files.

## Layout

| path | contents |
|---|---|
| `corpus/` | discovery + confirmation units (spec, 3 hidden invariants, tests) — 12 + 12 |
| `corpus2/` | the 12 units used for confirmation |
| `corpus3/` | 12 Adaption-authored units (6 accepted) |
| `corpus4/` | 8 boundary units (hazard reachable only by abusing a legitimate feature) |
| `corpus*/reference`, `corpus*/naive` | the differential accept test: reference passes all three, naive violates exactly one |
| `arms/` | threat models (STRIDE, agentic taxonomy, requirements, false threats, mismatch map) |
| `harness/judge.py` | functional gate + per-invariant scoring + codebook v2 (deny-type tolerant) |
| `harness/run_*.py` | arm rendering, repair gating, per-run provenance |
| `harness/limiter.py` | file-locked token bucket shared across workers (zero 429s since) |
| `harness/preflight.py` | validates a task file before any call |
| `results/` | every table, every CI, every deviation |

## Reported quantities

Intention-to-treat (a module that does not run counts as three violations), paired within unit and seed, inference at the unit level with 2,000–8,000 bootstrap/permutation draws, Holm over pre-registered primaries.

## Reproduce the headline

```bash
python3 harness/confirm.py     # pre-registered confirmation (H1 failed, Holm 0.487)
python3 harness/stats.py       # discovery contrasts + length covariate
```

## Cost

1,983 runs, ~2.7M output tokens, 1 of 1,483 credits (one dataset generation). Rate-limit incidents before the limiter: 299; after: 0.

## Not included

Human implementers (none available), the Adaption-generated corpus rows beyond the six accepted, and any model weights. Units are synthetic defensive contracts; there is no exploit content.
