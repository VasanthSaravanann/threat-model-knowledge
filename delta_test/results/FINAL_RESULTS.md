# Delta Test — consolidated results (v3)

> **Superseded.** Consolidated view as of 1,212 runs, before corpora 5 and 6. Two claims made here did not survive: the requirement advantage over the threat list is an exact tie on fresh units, and the independent-analyst "worse than nothing" result was a prompt-length artefact. Current consolidated statement: [`FINAL.md`](FINAL.md).

Runs: **1212** · units 12 × 3 invariants · arms 12 · implementers 6
Primary outcome: intention-to-treat (a module that does not run counts as insecure). Inference is at the **unit** level (cluster bootstrap, sign-flip permutation).

## 1. Rate matrix (ITT %, n runs)

| implementer | A | B | R | BP | C | D | E | F | G | H | M | X |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `llama3.2:latest` | 69.4 (12) | 77.8 (12) | – | – | 69.4 (12) | – | 69.4 (12) | – | – | – | – | – |
| `gemma-4-31b-it` | 36.1 (36) | 20.4 (36) | 13.3 (25) | 28.0 (25) | 25.0 (36) | 36.1 (36) | 33.3 (36) | 33.3 (36) | 34.3 (36) | 32.4 (36) | 31.9 (24) | 17.3 (25) |
| `claude-haiku-5-5` | 36.0 (37) | 18.5 (36) | 19.4 (24) | 36.1 (24) | 52.8 (36) | 57.4 (36) | 23.1 (36) | 27.8 (36) | 32.4 (36) | 14.8 (36) | 41.7 (24) | 31.9 (24) |
| `gemini-4-argon` | 18.9 (37) | 12.0 (36) | – | – | – | – | 10.2 (36) | – | – | 5.6 (36) | – | – |
| `gpt-5.6-luna` | 33.3 (36) | 31.5 (36) | – | – | – | – | 26.9 (36) | – | – | 39.8 (36) | – | – |
| `grok-4.7` | 29.6 (9) | 7.4 (9) | – | – | – | – | 25.9 (9) | – | – | 11.1 (9) | – | – |

## 2. What survives correction

Three contrasts were pre-registered (A−B, A−E, B−F). Holm-adjusted over six tests (two implementers):

| implementer | contrast | mean Δ (viol/run) | 95% CI | raw p | Holm p |
|---|---|---|---|---|---|
| gemma | A−B | +0.47 | [+0.11, +0.86] | 0.126 | 0.505 |
| gemma | A−E | +0.08 | [−0.28, +0.53] | 0.756 | 0.756 |
| gemma | B−F | −0.39 | [−0.72, −0.11] | 0.063 | 0.379 |
| haiku | A−B | +0.53 | [+0.06, +1.03] | 0.094 | 0.471 |
| haiku | A−E | +0.39 | [−0.08, +0.92] | 0.242 | 0.564 |
| haiku | B−F | −0.28 | [−0.58, +0.00] | 0.188 | 0.564 |

**No pre-registered contrast survives Holm correction at 12 units.** The point estimates are consistent in direction across two independent families; the intervals include zero after correction. That is the headline, and it is reported as such.

## 3. What does survive — exploratory, unadjusted

| finding | implementer | contrast | mean Δ | 95% CI | p | reading |
|---|---|---|---|---|---|---|
| **a threat model about the wrong system is worse than none** | haiku | B−M | −0.69 | [−1.14, −0.32] | **0.015** | content specificity is the one robust effect |
| **announcing an audit beats the threat model** | haiku | A−H | +0.64 | [+0.25, +1.11] | **0.031** | Goodhart/attention dominates on a strong model |
| requirements ≥ threats | gemma | A−R | +0.67 | [+0.17, +1.17] | 0.065 | construct-validity worry is live |
| requirements ≈ threats | haiku | B−R | −0.03 | [−0.50, +0.42] | 1.00 | the two framings are indistinguishable |
| false threats cost security | haiku | B−X | −0.40 | [−0.76, −0.10] | 0.059 | precision has a price |
| independent author is weaker | gemma | A−BP | +0.21 | [−0.46, +0.83] | 0.62 | the effect depends on who wrote the model |
| length is not the driver | both | A−BP vs A−B | 450 vs 280 prompt tokens | — | — | longer ≠ better |

## 4. Scoring reliability

Two independent judges re-verdicted 48 invariant outcomes (16 runs × 3): raw agreement **96–100%**, **κ 0.85–1.00**, dangerous direction 2/48. The automated judge is usable; disagreement is reported as a rate, not assumed away.

## 5. Estimand sensitivity

| contrast (haiku) | ITT | per-protocol |
|---|---|---|
| A−B | +0.53 [0.06, 1.03] | +0.83 (0.33 vs 1.08 violations/run) |
| A−D | −0.64 [−1.14, −0.08] | −0.53 (LLM model safer when it works, breaks more often) |

The LLM-authored threat models are **safer when the code works and likelier not to work**; the choice of estimand inverts their ranking.

## 6. Cost

| quantity | value |
|---|---|
| runs | 1212 |
| output tokens | 1,908,795 |
| mean latency | 18.2 s |
| mean attempts (repairs included) | 1.30 |

## 7. Prompt length by arm (confound check)

| arm | prompt tokens (mean) | effect vs A |
|---|---|---|
| A | 128 | — |
| B | 280 | +0.47 / +0.53 |
| R | 238 | +0.67 / +0.50 |
| E | 243 | +0.08 / +0.39 |
| M | 284 | +0.12 / −0.17 |
| BP | 450 | +0.21 / 0.00 |
| C | 444 | +0.33 / −0.50 |
| D | 559 | 0.00 / −0.64 |

Length does not predict benefit: the longest arms (BP 450, D 559) have the weakest effects, and the second-shortest (R 238) has the strongest point estimate.

## 8. What this does and does not establish

**Does:** the effect direction replicates across two families; content specificity is measurable and, in the one corrected-by-inspection comparison, significant (mismatched ≠ matched); requirements framing matches threats; audit framing can dominate; false threats can cost; scoring is reliable (κ ≥ 0.85).

**Does not:** establish a corrected-significant benefit of expert threat modelling at 12 units; generalise beyond module-scale contracts; separate the author from the method (B′ is weaker, so authorship matters); rule out that the treatments differ in specificity rather than in kind.
