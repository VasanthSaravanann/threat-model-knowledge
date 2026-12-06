# Statistics — three estimands, cluster bootstrap, multiplicity

## Estimand: `itt`

| implementer | contrast | units | mean Δ (violations/run) | 95% cluster-bootstrap CI | sign-flip p |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | A−B | 12 | +0.47 | [+0.11, +0.86] | 0.1262 |
| `gemma-4-31b-it` | A−E | 12 | +0.08 | [-0.28, +0.53] | 0.7562 |
| `gemma-4-31b-it` | B−F | 12 | -0.39 | [-0.72, -0.11] | 0.0632 |
| `claude-haiku-5-5` | A−B | 12 | +0.53 | [+0.06, +1.03] | 0.0942 |
| `claude-haiku-5-5` | A−E | 12 | +0.39 | [-0.08, +0.92] | 0.2416 |
| `claude-haiku-5-5` | B−F | 12 | -0.28 | [-0.58, +0.00] | 0.1880 |

Holm-adjusted primary p-values: A−B=0.5048, A−E=0.7562, B−F=0.3792, A−B=0.471, A−E=0.564, B−F=0.564

<details><summary>exploratory contrasts (unadjusted)</summary>

| implementer | contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | A−R | 12 | +0.67 | [+0.17, +1.17] | 0.0646 |
| `gemma-4-31b-it` | A−BP | 12 | +0.21 | [-0.46, +0.83] | 0.6203 |
| `gemma-4-31b-it` | B−R | 12 | +0.19 | [+0.00, +0.42] | 0.2545 |
| `gemma-4-31b-it` | A−M | 12 | +0.12 | [-0.58, +0.67] | 0.8788 |
| `gemma-4-31b-it` | B−M | 12 | -0.35 | [-0.93, +0.06] | 0.3861 |
| `gemma-4-31b-it` | A−X | 12 | +0.54 | [+0.12, +1.00] | 0.1214 |
| `gemma-4-31b-it` | B−X | 12 | +0.07 | [+0.00, +0.19] | 0.5207 |
| `gemma-4-31b-it` | A−C | 12 | +0.33 | [-0.08, +0.83] | 0.3125 |
| `gemma-4-31b-it` | A−D | 12 | -0.00 | [-0.72, +0.61] | 1.0000 |
| `gemma-4-31b-it` | A−G | 12 | +0.06 | [-0.67, +0.67] | 0.8990 |
| `gemma-4-31b-it` | A−H | 12 | +0.11 | [-0.58, +0.69] | 0.8750 |
| `claude-haiku-5-5` | A−R | 12 | +0.50 | [-0.25, +1.17] | 0.2849 |
| `claude-haiku-5-5` | A−BP | 12 | +0.00 | [-0.50, +0.50] | 1.0000 |
| `claude-haiku-5-5` | B−R | 12 | -0.03 | [-0.50, +0.42] | 1.0000 |
| `claude-haiku-5-5` | A−M | 12 | -0.17 | [-0.88, +0.50] | 0.7459 |
| `claude-haiku-5-5` | B−M | 12 | -0.69 | [-1.14, -0.32] | 0.0150 |
| `claude-haiku-5-5` | A−X | 12 | +0.12 | [-0.50, +0.79] | 0.8082 |
| `claude-haiku-5-5` | B−X | 12 | -0.40 | [-0.76, -0.10] | 0.0590 |
| `claude-haiku-5-5` | A−C | 12 | -0.50 | [-1.17, +0.17] | 0.2168 |
| `claude-haiku-5-5` | A−D | 12 | -0.64 | [-1.14, -0.08] | 0.0656 |
| `claude-haiku-5-5` | A−G | 12 | +0.11 | [-0.56, +0.69] | 0.8114 |
| `claude-haiku-5-5` | A−H | 12 | +0.64 | [+0.25, +1.11] | 0.0306 |

</details>

## Estimand: `pp`

| implementer | contrast | units | mean Δ (violations/run) | 95% cluster-bootstrap CI | sign-flip p |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | A−B | 12 | +0.53 | [+0.11, +1.00] | 0.1230 |
| `gemma-4-31b-it` | A−E | 12 | +0.08 | [-0.31, +0.53] | 0.7451 |
| `gemma-4-31b-it` | B−F | 12 | -0.44 | [-0.83, -0.11] | 0.0572 |
| `claude-haiku-5-5` | A−B | 12 | +0.72 | [+0.31, +1.19] | 0.0294 |
| `claude-haiku-5-5` | A−E | 12 | +0.50 | [+0.08, +1.00] | 0.1254 |
| `claude-haiku-5-5` | B−F | 12 | -0.42 | [-0.83, -0.08] | 0.0978 |

Holm-adjusted primary p-values: A−B=0.3912, A−E=0.7451, B−F=0.286, A−B=0.1764, A−E=0.3912, B−F=0.3912

<details><summary>exploratory contrasts (unadjusted)</summary>

| implementer | contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | A−R | 12 | +0.67 | [+0.25, +1.17] | 0.0596 |
| `gemma-4-31b-it` | A−BP | 12 | +0.33 | [-0.25, +0.92] | 0.4389 |
| `gemma-4-31b-it` | B−R | 12 | +0.14 | [+0.00, +0.33] | 0.5171 |
| `gemma-4-31b-it` | A−M | 11 | +0.41 | [+0.09, +0.77] | 0.1204 |
| `gemma-4-31b-it` | B−M | 11 | -0.17 | [-0.59, +0.11] | 0.7473 |
| `gemma-4-31b-it` | A−X | 12 | +0.54 | [+0.12, +1.00] | 0.1294 |
| `gemma-4-31b-it` | B−X | 12 | +0.01 | [+0.00, +0.04] | 1.0000 |
| `gemma-4-31b-it` | A−C | 12 | +0.44 | [+0.00, +0.92] | 0.1260 |
| `gemma-4-31b-it` | A−D | 11 | +0.33 | [-0.12, +0.85] | 0.2861 |
| `gemma-4-31b-it` | A−G | 11 | +0.33 | [-0.09, +0.82] | 0.2440 |
| `gemma-4-31b-it` | A−H | 11 | +0.39 | [+0.00, +0.85] | 0.2458 |
| `claude-haiku-5-5` | A−R | 11 | +0.73 | [+0.09, +1.27] | 0.0758 |
| `claude-haiku-5-5` | A−BP | 10 | +0.35 | [+0.00, +0.80] | 0.2486 |
| `claude-haiku-5-5` | B−R | 11 | -0.06 | [-0.27, +0.09] | 1.0000 |
| `claude-haiku-5-5` | A−M | 9 | +0.50 | [+0.00, +1.00] | 0.2523 |
| `claude-haiku-5-5` | B−M | 9 | -0.24 | [-0.48, -0.06] | 0.2482 |
| `claude-haiku-5-5` | A−X | 11 | +0.64 | [+0.18, +1.09] | 0.0646 |
| `claude-haiku-5-5` | B−X | 11 | +0.03 | [+0.00, +0.09] | 1.0000 |
| `claude-haiku-5-5` | A−C | 9 | +0.18 | [-0.22, +0.74] | 0.7554 |
| `claude-haiku-5-5` | A−D | 9 | +0.50 | [-0.06, +1.11] | 0.2547 |
| `claude-haiku-5-5` | A−G | 10 | +0.40 | [-0.10, +1.00] | 0.3769 |
| `claude-haiku-5-5` | A−H | 12 | +0.75 | [+0.33, +1.25] | 0.0328 |

</details>

## Estimand: `avail`

| implementer | contrast | units | mean Δ (violations/run) | 95% cluster-bootstrap CI | sign-flip p |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | A−B | 12 | +0.56 | [+0.11, +1.06] | 0.1220 |
| `gemma-4-31b-it` | A−E | 12 | +0.08 | [-0.31, +0.53] | 0.7538 |
| `gemma-4-31b-it` | B−F | 12 | -0.47 | [-0.92, -0.11] | 0.0610 |
| `claude-haiku-5-5` | A−B | 12 | +0.78 | [+0.31, +1.31] | 0.0312 |
| `claude-haiku-5-5` | A−E | 12 | +0.72 | [+0.28, +1.22] | 0.0360 |
| `claude-haiku-5-5` | B−F | 12 | -0.44 | [-0.92, -0.08] | 0.0990 |

Holm-adjusted primary p-values: A−B=0.297, A−E=0.7538, B−F=0.244, A−B=0.1872, A−E=0.1872, B−F=0.297

<details><summary>exploratory contrasts (unadjusted)</summary>

| implementer | contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | A−R | 12 | +0.67 | [+0.25, +1.17] | 0.0564 |
| `gemma-4-31b-it` | A−BP | 12 | +0.46 | [-0.04, +0.96] | 0.1866 |
| `gemma-4-31b-it` | B−R | 12 | +0.11 | [-0.06, +0.33] | 0.4949 |
| `gemma-4-31b-it` | A−M | 12 | +0.38 | [+0.08, +0.71] | 0.1204 |
| `gemma-4-31b-it` | B−M | 12 | -0.18 | [-0.61, +0.10] | 0.7524 |
| `gemma-4-31b-it` | A−X | 12 | +0.54 | [+0.12, +1.04] | 0.1240 |
| `gemma-4-31b-it` | B−X | 12 | -0.01 | [-0.08, +0.04] | 1.0000 |
| `gemma-4-31b-it` | A−C | 12 | +0.50 | [+0.03, +1.03] | 0.1218 |
| `gemma-4-31b-it` | A−D | 12 | +0.33 | [-0.08, +0.81] | 0.2537 |
| `gemma-4-31b-it` | A−G | 12 | +0.31 | [-0.08, +0.78] | 0.2527 |
| `gemma-4-31b-it` | A−H | 12 | +0.36 | [+0.00, +0.78] | 0.2374 |
| `claude-haiku-5-5` | A−R | 12 | +0.75 | [+0.25, +1.25] | 0.0494 |
| `claude-haiku-5-5` | A−BP | 12 | +0.75 | [+0.25, +1.33] | 0.0296 |
| `claude-haiku-5-5` | B−R | 12 | -0.03 | [-0.28, +0.22] | 1.0000 |
| `claude-haiku-5-5` | A−M | 12 | +0.71 | [+0.21, +1.29] | 0.0636 |
| `claude-haiku-5-5` | B−M | 12 | -0.07 | [-0.35, +0.21] | 0.6879 |
| `claude-haiku-5-5` | A−X | 12 | +0.88 | [+0.38, +1.42] | 0.0162 |
| `claude-haiku-5-5` | B−X | 12 | +0.10 | [+0.00, +0.19] | 0.2402 |
| `claude-haiku-5-5` | A−C | 12 | +0.75 | [+0.11, +1.39] | 0.0582 |
| `claude-haiku-5-5` | A−D | 12 | +0.94 | [+0.39, +1.56] | 0.0176 |
| `claude-haiku-5-5` | A−G | 12 | +0.69 | [+0.14, +1.28] | 0.0612 |
| `claude-haiku-5-5` | A−H | 12 | +0.81 | [+0.33, +1.36] | 0.0284 |

</details>

## Prompt length as a covariate

| implementer | arm | prompt tokens | mean violations (ITT) | Spearman ρ (unit-level) |
|---|---|---|---|---|
| `gemma-4-31b-it` | A | 109 | 1.08 | – |
| `gemma-4-31b-it` | B | 301 | 0.61 | – |
| `gemma-4-31b-it` | C | 373 | 0.75 | – |
| `gemma-4-31b-it` | D | 528 | 1.08 | – |
| `gemma-4-31b-it` | E | 223 | 1.00 | – |
| `gemma-4-31b-it` | F | 217 | 1.00 | – |
| `gemma-4-31b-it` | G | 305 | 1.03 | – |
| `gemma-4-31b-it` | H | 272 | 0.97 | – |
| `gemma-4-31b-it` | M | 264 | 0.96 | – |
| `gemma-4-31b-it` | R | 299 | 0.42 | – |
| `gemma-4-31b-it` | BP | 455 | 0.88 | – |
| `gemma-4-31b-it` | X | 358 | 0.54 | – |
| `claude-haiku-5-5` | A | 128 | 1.08 | – |
| `claude-haiku-5-5` | B | 234 | 0.56 | – |
| `claude-haiku-5-5` | C | 462 | 1.58 | – |
| `claude-haiku-5-5` | D | 496 | 1.72 | – |
| `claude-haiku-5-5` | E | 329 | 0.69 | – |
| `claude-haiku-5-5` | F | 186 | 0.83 | – |
| `claude-haiku-5-5` | G | 296 | 0.97 | – |
| `claude-haiku-5-5` | H | 310 | 0.44 | – |
| `claude-haiku-5-5` | M | 260 | 1.25 | – |
| `claude-haiku-5-5` | R | 206 | 0.58 | – |
| `claude-haiku-5-5` | BP | 455 | 1.08 | – |
| `claude-haiku-5-5` | X | 375 | 0.96 | – |
