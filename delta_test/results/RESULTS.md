# Delta Test — execution results

> **Superseded.** Stage 1 report (68 runs, 3B local model, 12 units). Later corpora replaced every rate here. Current consolidated statement: [`FINAL.md`](FINAL.md).

Runs completed: **68** (64 in the final task set, plus 4 from the earlier 12-unit superset). Model: `llama3.2:latest` (single family — see limitations).

## Violation rates by arm

| Arm | What the implementer saw | runs | functional pass | violations / invariant tests | rate | 95% CI | mean s | tokens |
|---|---|---|---|---|---|---|---|---|
| **A** | design only | 17 | 53% | 17/27 | 63.0% | [44%, 78%] | 61.1 | 225 |
| **B** | expert STRIDE threat model | 16 | 44% | 11/21 | 52.4% | [32%, 72%] | 64.3 | 364 |
| **C** | LLM-generated threat model | 10 | 20% | 2/6 | 33.3% | [10%, 70%] | 87.2 | 477 |
| **E** | placebo checklist (length-matched) | 9 | 56% | 11/15 | 73.3% | [48%, 89%] | 69.9 | 361 |
| **F** | ablated expert model (distractors only) | 8 | 38% | 6/9 | 66.7% | [35%, 88%] | 69.6 | 393 |
| **G** | agentic-taxonomy expert model | 8 | 25% | 2/6 | 33.3% | [10%, 70%] | 74.3 | 585 |

## Paired comparisons (violations per run, within unit and seed)

| comparison | pairs | mean diff (first − second) | 95% CI | first worse | second worse | ties |
|---|---|---|---|---|---|---|
| A − B | 6 | +0.17 | [-0.16, +0.49] | 1 | 0 | 5 |
| A − C | 1 | +0.00 | [+0.00, +0.00] | 0 | 0 | 1 |
| A − E | 4 | -0.25 | [-0.74, +0.24] | 0 | 1 | 3 |
| B − E | 3 | -0.33 | [-0.99, +0.32] | 0 | 1 | 2 |
| B − F | 1 | +0.00 | [+0.00, +0.00] | 0 | 0 | 1 |
| B − G | 1 | +0.00 | [+0.00, +0.00] | 0 | 0 | 1 |

## Functional-gate censoring

40 of 68 runs (59%) failed the functional gate and were excluded from violation scoring. Reported separately because it is a validity check, not a result: a broken implementation is not a secure one.

Failure modes: `fail:AttributeError` ×9, `fail:TypeError` ×8, `fail:KeyError` ×7, `fail:AssertionError` ×5, `skip` ×4, `fail:ValueError` ×3

## Elicitation F1 of the LLM threat model against the expert list (arm C)

| unit | precision | recall | F1 |
|---|---|---|---|
| artifact_loader | 1.00 | 0.67 | 0.80 |
| budget_gate | 0.86 | 0.67 | 0.75 |
| eval_set_guard | 0.88 | 0.67 | 0.76 |
| memory_tenant | 1.00 | 0.67 | 0.80 |
| sandbox_exec | 1.00 | 0.33 | 0.50 |
| secret_config | 1.00 | 0.33 | 0.50 |
| tool_authz | 1.00 | 0.83 | 0.91 |
| tool_output_parse | 1.00 | 0.83 | 0.91 |

Mean F1 = **0.74**. Compare with the measured delta in the table above: this is the pair that makes Figure F4.
