# R_blind — the information test

Requirements authored from the spec alone, by a process that never saw a threat model.

| implementer | arm | units | runs | ITT rate |
|---|---|---|---|---|
| `gemma-4-31b-it` | A | 24 | 72 | 39.8% |
| `gemma-4-31b-it` | B | 24 | 72 | 25.5% |
| `gemma-4-31b-it` | R | 24 | 61 | 15.3% |
| `gemma-4-31b-it` | RB | 24 | 48 | 38.2% |
| `gemma-4-31b-it` | E | 24 | 72 | 32.9% |
| `gemma-4-26b-a4b-it` | A | 24 | 48 | 37.5% |
| `gemma-4-26b-a4b-it` | B | 24 | 48 | 39.6% |
| `gemma-4-26b-a4b-it` | R | 24 | 48 | 18.8% |
| `gemma-4-26b-a4b-it` | RB | 24 | 48 | 41.7% |
| `gemma-4-26b-a4b-it` | E | 24 | 48 | 38.2% |

## Paired, unit-level (ITT)

| implementer | contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | B−RB | 12 | -0.64 | [-1.25, -0.14] | 0.0689 |
| `gemma-4-31b-it` | R−RB | 12 | -0.83 | [-1.50, -0.25] | 0.0350 |
| `gemma-4-31b-it` | A−RB | 12 | -0.17 | [-0.83, +0.42] | 0.8131 |
| `gemma-4-31b-it` | A−B | 24 | +0.43 | [+0.12, +0.76] | 0.0186 |
| `gemma-4-31b-it` | A−R | 24 | +0.74 | [+0.43, +1.07] | 0.0001 |
| `gemma-4-31b-it` | R−B | 24 | -0.31 | [-0.53, -0.11] | 0.0145 |
| `gemma-4-26b-a4b-it` | B−RB | 24 | -0.06 | [-0.50, +0.40] | 0.8703 |
| `gemma-4-26b-a4b-it` | R−RB | 24 | -0.69 | [-1.08, -0.31] | 0.0027 |
| `gemma-4-26b-a4b-it` | A−RB | 24 | -0.12 | [-0.44, +0.12] | 0.5956 |
| `gemma-4-26b-a4b-it` | A−B | 24 | -0.06 | [-0.50, +0.33] | 0.8486 |
| `gemma-4-26b-a4b-it` | A−R | 24 | +0.56 | [+0.27, +0.85] | 0.0019 |
| `gemma-4-26b-a4b-it` | R−B | 24 | -0.62 | [-1.08, -0.23] | 0.0106 |

## Reading (violations: lower is better, so a NEGATIVE delta means the first arm is better)

| contrast | gemma-31b | gemma-26b | reading |
|---|---|---|---|
| B − R_blind | -0.64 [-1.25, -0.14] p 0.069 | -0.06 [-0.50, +0.40] p 0.870 | threat model vs generic requirements |
| R − R_blind | -0.83 [-1.50, -0.25] p 0.035 | -0.69 [-1.08, -0.31] p 0.003 | specific vs generic requirements |
| A − R_blind | -0.17 [-0.83, +0.42] p 0.813 | -0.12 [-0.44, +0.12] p 0.596 | generic requirements vs nothing |
| A − B | +0.43 [+0.12, +0.76] p 0.019 | -0.06 [-0.50, +0.33] p 0.849 | threat model vs nothing |
| A − R | +0.74 [+0.43, +1.07] p 0.000 | +0.56 [+0.27, +0.85] p 0.002 | specific requirements vs nothing |

## Verdict
**Generic requirements written from the spec alone do nothing** (A−R_blind ≈ 0 on both implementers, and worse than the threat model on the 31B model). **The active ingredient is specificity to the mechanism**, not register and not the act of threat modelling: a generic line ('the module shall validate all inputs') is inert, while a line naming the exact check is worth 0.7–0.8 violations per run.

The pre-registered H1 asked whether threat modelling carries information requirement-writing does not. The answer, measured: it carries *specificity*, and blind requirement-writing does not produce it. When that specificity is present, the imperative form is the better container (R beats B by 0.31, p 0.015).
