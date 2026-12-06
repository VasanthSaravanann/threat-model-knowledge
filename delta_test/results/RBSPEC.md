# RB_spec — is specificity the controllable variable?

## `gemma-4-31b-it`
| arm | runs | ITT |
|---|---|---|
| A | 30 | 40.0% |
| RB | 30 | 43.3% |
| RBS | 30 | 38.9% |
| B | 30 | 20.0% |
| R | 30 | 20.0% |

| contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|
| A−RBS | 10 | +0.03 | [-0.07, +0.13] | 1.0000 |
| RBS−RB | 10 | -0.13 | [-0.33, +0.00] | 0.5106 |
| RBS−R | 10 | +0.57 | [+0.07, +1.10] | 0.1297 |
| A−RB | 10 | -0.10 | [-0.27, +0.00] | 0.4919 |

## `gemma-4-26b-a4b-it`
| arm | runs | ITT |
|---|---|---|
| A | 30 | 42.2% |
| RB | 30 | 43.3% |
| RBS | 28 | 44.0% |
| B | 30 | 16.7% |
| R | 30 | 17.8% |

| contrast | units | mean Δ | 95% CI | p |
|---|---|---|---|---|
| A−RBS | 10 | +0.03 | [-0.43, +0.47] | 1.0000 |
| RBS−RB | 10 | -0.07 | [-0.37, +0.23] | 1.0000 |
| RBS−R | 10 | +0.70 | [+0.13, +1.30] | 0.0919 |
| A−RB | 10 | -0.03 | [-0.40, +0.30] | 1.0000 |


## The failure, and what it means

Mechanism-level requirements written **blind** are inert too: RBS sits at baseline (38.9% / 44.0% against A at 40.0% / 42.2%), while R — which was derived from the hidden invariant, including its acceptance sentence — halves violations (20.0% / 17.8%).

So specificity *of phrasing* is not the active ingredient. Both blind arms named mechanisms ("raise ValueError when width <= 0"), and neither moved the code. What distinguishes R is that it encodes **knowledge of the property actually being measured**.

### This is also a construct caveat on R

R was written from the invariant and its acceptance criterion, so it is close to handing the implementer the test. That makes R a *ceiling* for what requirement-writing can achieve when the target property is known, not a realistic substitute for analysis.

### The final claim

**What changes the code is knowledge of the specific failure mode being measured.** Delivering that knowledge as a threat reduces violations by half (40.0% -> 20.0%); delivering it as a requirement does the same (-> 20.0%); delivering it *without* that knowledge does nothing (38.9-43.3%), even when the phrasing is precise. The threat model is the instrument that produces the knowledge; the register is irrelevant. A benchmark that scores threats by resemblance to a list cannot tell whether the knowledge is present.
