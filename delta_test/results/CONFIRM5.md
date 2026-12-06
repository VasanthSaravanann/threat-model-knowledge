# Corpus 5 — confirmatory test of the three claims

Runs: **480** (10 units × 4 arms × 2 implementers × 3 seeds)

## `gemma-4-31b-it` (240 runs)

| arm | units | runs | functional | ITT |
|---|---|---|---|---|
| A | 10 | 30 | 80% | 40.0% |
| B | 10 | 30 | 83% | 20.0% |
| R | 10 | 30 | 87% | 20.0% |
| RB | 10 | 30 | 77% | 43.3% |

| claim | contrast | units | mean Δ | 95% CI | p | Holm |
|---|---|---|---|---|---|---|
| C1 generic requirements inert | A−RB | 10 | -0.10 | [-0.23, +0.00] | 0.4982 | 0.9964 |
| C2 specific requirements work | A−R | 10 | +0.60 | [+0.13, +1.10] | 0.1230 | 0.3690 |
| C3 specific beats threat list | R−B | 10 | +0.00 | [-0.30, +0.30] | 1.0000 | 1.0000 |

## `gemma-4-26b-a4b-it` (240 runs)

| arm | units | runs | functional | ITT |
|---|---|---|---|---|
| A | 10 | 30 | 83% | 42.2% |
| B | 10 | 30 | 87% | 16.7% |
| R | 10 | 30 | 87% | 17.8% |
| RB | 10 | 30 | 80% | 43.3% |

| claim | contrast | units | mean Δ | 95% CI | p | Holm |
|---|---|---|---|---|---|---|
| C1 generic requirements inert | A−RB | 10 | -0.03 | [-0.40, +0.30] | 1.0000 | 1.0000 |
| C2 specific requirements work | A−R | 10 | +0.73 | [+0.20, +1.40] | 0.0616 | 0.1849 |
| C3 specific beats threat list | R−B | 10 | +0.03 | [-0.27, +0.30] | 1.0000 | 1.0000 |

