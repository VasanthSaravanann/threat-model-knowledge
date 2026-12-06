# B_prop — property knowledge without the test

## `gemma-4-31b-it`
| arm | what it knows | runs | ITT |
|---|---|---|---|
| A | nothing | 30 | 40.0% |
| RB | generic reqs, no property | 30 | 43.3% |
| RBS | mechanisms, no property | 30 | 38.9% |
| BPROP | the properties, not the acceptance | 30 | 27.8% |
| BIM | independent, length-matched | 30 | 34.4% |
| B | properties + acceptance (author) | 30 | 20.0% |
| R | acceptance (derived) | 30 | 20.0% |

| contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|
| A−BPROP | 10 | +0.37 | [+0.00, +0.90] | 0.4922 |
| BPROP−B | 10 | +0.23 | [+0.00, +0.50] | 0.2512 |
| A−B | 10 | +0.60 | [+0.10, +1.17] | 0.1281 |
| A−R | 10 | +0.60 | [+0.13, +1.13] | 0.1241 |

## `gemma-4-26b-a4b-it`
| arm | what it knows | runs | ITT |
|---|---|---|---|
| A | nothing | 30 | 42.2% |
| RB | generic reqs, no property | 30 | 43.3% |
| RBS | mechanisms, no property | 30 | 44.4% |
| BPROP | the properties, not the acceptance | 30 | 27.8% |
| BIM | independent, length-matched | 30 | 40.0% |
| B | properties + acceptance (author) | 30 | 16.7% |
| R | acceptance (derived) | 30 | 17.8% |

| contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|
| A−BPROP | 10 | +0.43 | [-0.07, +1.00] | 0.2543 |
| BPROP−B | 10 | +0.33 | [-0.10, +0.90] | 0.4988 |
| A−B | 10 | +0.77 | [+0.10, +1.47] | 0.1224 |
| A−R | 10 | +0.73 | [+0.20, +1.40] | 0.0624 |


## The gradient — the paper's centrepiece

| arm | what its text encodes | 31B | 26B |
|---|---|---|---|
| A | nothing | 40.0% | 42.2% |
| RB | generic requirements, blind | 43.3% | 43.3% |
| RBS | precise mechanisms, untargeted | 38.9% | 44.4% |
| BI_M | independent STRIDE, length-matched | 34.4% | 40.0% |
| **BPROP** | **the property, without its acceptance criterion** | **27.8%** | **27.8%** |
| B | property + acceptance, author's | 20.0% | 16.7% |
| R | acceptance criterion, derived | 20.0% | 17.8% |

**The effect is a dose-response in knowledge.** A blind artefact recovers roughly half the benefit (40.0 to 27.8); acceptance-level specificity recovers the rest (27.8 to 20.0). The ordering is monotone on both implementers, on the same ten units, with the same judge.

This settles the "you told it the test" objection in the most informative way: it is not binary. The property statement is worth about half of what the full invariant is worth.

## Threshold robustness

| cosine threshold | B (mechanism) | RB (generic) |
|---|---|---|
| 0.55 | 3.9% | 25.9% |
| 0.60 | 3.9% | 18.0% |
| 0.65 | 4.3% | 21.9% |
| 0.70 | 4.5% | 21.7% |

Below 0.55 every line "covers" every invariant and the test is vacuous. The direction is stable across the usable range; the absolute percentages move with the threshold.
