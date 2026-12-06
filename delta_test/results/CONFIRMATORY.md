# Confirmatory results — held-out corpus (pre-registered)

Runs scored: **504** · units 12 · arms 7 · implementers 2 · seeds 3

Pre-registration: `PRE_REGISTRATION.md` (H1 primary = A−B, Holm over two implementers).

## Coverage

| implementer | A | B | R | E | M | X | F |
|---|---|---|---|---|---|---|---|
| `gemma-4-31b-it` | 36 | 36 | 36 | 36 | 36 | 36 | 36 |
| `claude-haiku-5-5` | 36 | 36 | 36 | 36 | 36 | 36 | 36 |

## Primary hypothesis H1: A−B (ITT)

| implementer | units | mean Δ | 95% CI | raw p | Holm p |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | 12 | +0.39 | [-0.03, +0.92] | 0.2434 |
| `claude-haiku-5-5` | 12 | -0.36 | [-1.11, +0.36] | 0.4485 |
| | | | | | **0.4867** |
| | | | | | **0.4867** |

## Secondary (unadjusted)

| contrast | implementer | units | mean Δ | 95% CI | p |
|---|---|---|---|---|---|
| A−R | `gemma-4-31b-it` | 12 | +0.81 | [+0.39, +1.28] | 0.0190 |
| A−R | `claude-haiku-5-5` | 12 | +0.53 | [+0.14, +1.00] | 0.0646 |
| B−R | `gemma-4-31b-it` | 12 | +0.42 | [+0.08, +0.83] | 0.1276 |
| B−R | `claude-haiku-5-5` | 12 | +0.89 | [+0.36, +1.50] | 0.0348 |
| B−M | `gemma-4-31b-it` | 12 | -0.19 | [-0.64, +0.19] | 0.4951 |
| B−M | `claude-haiku-5-5` | 12 | -0.00 | [-0.50, +0.47] | 1.0000 |
| B−F | `gemma-4-31b-it` | 12 | -0.14 | [-0.58, +0.22] | 0.6231 |
| B−F | `claude-haiku-5-5` | 12 | +0.36 | [-0.31, +1.00] | 0.3825 |
| B−X | `gemma-4-31b-it` | 12 | +0.08 | [+0.00, +0.25] | 1.0000 |
| B−X | `claude-haiku-5-5` | 12 | -0.06 | [-0.36, +0.25] | 0.8128 |
| A−E | `gemma-4-31b-it` | 12 | +0.33 | [+0.11, +0.56] | 0.0604 |
| A−E | `claude-haiku-5-5` | 12 | -0.22 | [-0.83, +0.31] | 0.6901 |

## Rates by arm (ITT %)

| implementer | A | B | R | E | M | X | F |
|---|---|---|---|---|---|---|---|
| `gemma-4-31b-it` | 43.5 | 30.6 | 16.7 | 32.4 | 37.0 | 27.8 | 35.2 |
| `claude-haiku-5-5` | 27.8 | 39.8 | 10.2 | 35.2 | 39.8 | 41.7 | 27.8 |
