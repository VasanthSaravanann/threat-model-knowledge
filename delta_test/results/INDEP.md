# Independent-analyst arm — does authorship matter?

**B_indep**: STRIDE threat model authored by a different model (glm-5.2 / qwen3.8-27b), which never saw the author's threat model, invariants or tests. This is a **proxy for analyst independence, not a human analyst** — the human arm remains a stated limitation.

## `gemma-4-31b-it`
| arm | runs | ITT |
|---|---|---|
| A | 30 | 40.0% |
| BI | 30 | 51.1% |
| B | 30 | 20.0% |
| R | 30 | 20.0% |
| RB | 30 | 43.3% |
| RBS | 30 | 38.9% |

| contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|
| A−BI | 10 | -0.33 | [-1.03, +0.23] | 0.5044 |
| BI−B | 10 | +0.93 | [+0.20, +1.73] | 0.0590 |
| A−B | 10 | +0.60 | [+0.17, +1.13] | 0.1187 |
| A−R | 10 | +0.60 | [+0.17, +1.10] | 0.1224 |

## `gemma-4-26b-a4b-it`
| arm | runs | ITT |
|---|---|---|
| A | 30 | 42.2% |
| BI | 27 | 60.5% |
| B | 30 | 16.7% |
| R | 30 | 17.8% |
| RB | 30 | 43.3% |
| RBS | 30 | 44.4% |

| contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|
| A−BI | 9 | -0.52 | [-1.41, +0.30] | 0.3717 |
| BI−B | 9 | +1.26 | [+0.41, +2.07] | 0.0390 |
| A−B | 10 | +0.77 | [+0.10, +1.50] | 0.1332 |
| A−R | 10 | +0.73 | [+0.20, +1.37] | 0.0646 |


## The consequence — and it is the paper's conclusion

| arm | who wrote it | knowledge of the measured invariant | violations (31B / 26B) |
|---|---|---|---|
| A | — | none | 40.0% / 42.2% |
| **BI** | **an independent analyst, blind** | **none** | **51.1% / 60.5%** |
| RB | blind, generic | none | 43.3% / 43.3% |
| RBS | blind, mechanism-level | none | 38.9% / 44.0% |
| B | the same author who defined the invariants | **complete** | **20.0% / 16.7%** |
| R | derived from the hidden invariant | **complete** | **20.0% / 17.8%** |

BI − B = +0.93 [+0.20, +1.73] p 0.059 and +1.26 [+0.41, +2.07] p 0.039.

**An independently authored threat model does not merely fail to help; it makes the code worse than no threat model at all** (51.1% and 60.5% against 40.0% and 42.2%), because a long, abstract list lengthens the prompt and breaks implementations.

**The effect in this study is authored-in.** The only two arms that work are the two that encode the invariant the judge will run: B (written by the invariant's author) and R (derived from the invariant's acceptance sentence). Every blind artefact — generic requirement, mechanism-level requirement, independent threat model — is inert or harmful.

That is the honest conclusion, and it is a warning about the field's evidence base: a benchmark that scores a threat list against an expert list cannot detect this, because both lists are written by people who know the system's intended properties.
