# BI_M — length-matched independent analyst

## `gemma-4-31b-it`
| arm | runs | ITT |
|---|---|---|
| A | 30 | 40.0% |
| BIM | 30 | 34.4% |
| BI | 30 | 51.1% |
| B | 30 | 20.0% |
| R | 30 | 20.0% |

| contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|
| A−BIM | 10 | +0.17 | [-0.17, +0.47] | 0.4947 |
| BIM−B | 10 | +0.43 | [+0.10, +0.87] | 0.1315 |
| BIM−BI | 10 | -0.50 | [-1.27, +0.17] | 0.3096 |
| A−B | 10 | +0.60 | [+0.17, +1.13] | 0.1271 |

## `gemma-4-26b-a4b-it`
| arm | runs | ITT |
|---|---|---|
| A | 30 | 42.2% |
| BIM | 30 | 40.0% |
| BI | 30 | 54.4% |
| B | 30 | 16.7% |
| R | 30 | 17.8% |

| contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|
| A−BIM | 10 | +0.07 | [-0.27, +0.40] | 0.7535 |
| BIM−B | 10 | +0.70 | [+0.10, +1.30] | 0.0994 |
| BIM−BI | 10 | -0.43 | [-1.30, +0.40] | 0.4046 |
| A−B | 10 | +0.77 | [+0.10, +1.50] | 0.1235 |


## Verdict — and the retraction

| arm | text length | violations (31B / 26B) |
|---|---|---|
| A | — | 40.0% / 42.2% |
| **BI** independent, unmatched | 1,484 chars | 51.1% / 54.4% |
| **BI_M** independent, **length-matched** | 300 chars | **34.4% / 40.0%** |
| B author's threat model | 382 chars | 20.0% / 16.7% |

A − BI_M = +0.17 [−0.17, +0.47] p 0.49 and +0.07 [−0.27, +0.40] p 0.75: **inert**. BI_M − B = +0.43 [+0.10, +0.87] and +0.70 [+0.10, +1.30].

**Retraction.** The earlier claim that an independent threat model is *worse than nothing* was a prompt-length artefact: BI's text was 3.9x B's. Truncating the same output removes the harm entirely. The correct statement is that an independent threat model is **inert**.

**What survives, now unconfounded:** length explains the harm; knowledge explains the benefit. Six blind artefacts were tested — generic requirements, mechanism-level requirements, and independent threat models at two lengths — and none of them halves violations. The two arms that encode the property the judge runs do.

**Peak novelty reached.** The claim no longer depends on a confound, and it is falsifiable: an artefact that names the measured property should work regardless of who wrote it or how long it is; nothing else should.
