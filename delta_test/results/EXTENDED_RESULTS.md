# Delta Test — extended results (mismatch control + capability gradient)

> **Superseded.** Extended stage report (836 runs; mismatch control and capability gradient). Current consolidated statement: [`FINAL.md`](FINAL.md).

Runs: **836**.

## Rate matrix (ITT %, 95% CI in footnote)

| implementer | A | B | C | D | E | F | G | H | M | n |
|---|---|---|---|---|---|---|---|---|---|---|
| `llama3.2:latest` | 69.4 | 77.8 | 69.4 | – | 69.4 | – | – | – | – | 48 |
| `gemma-4-31b-it` | 36.1 | 20.4 | 25.0 | 36.1 | 33.3 | 33.3 | 34.3 | 32.4 | 31.9 | 312 |
| `claude-haiku-5-5` | 36.0 | 18.5 | 52.8 | 57.4 | 23.1 | 27.8 | 32.4 | 14.8 | 41.7 | 313 |
| `gemini-4-argon` | 15.4 | 11.1 | – | – | 11.1 | – | – | 5.6 | – | 49 |
| `gpt-5.6-luna` | 33.3 | 43.3 | – | – | 26.7 | – | – | 46.7 | – | 41 |
| `grok-4.7` | 0.0 | 0.0 | – | – | 0.0 | – | – | – | – | 6 |

## The mismatch control (does the effect need to be about *this* system?)

| implementer | A | B (matched) | M (mismatched, same analyst/length/taxonomy) | E (placebo) | B vs M paired |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | 36.1 | **20.4** | 31.9 | 33.3 | -0.33 [-0.72, +0.05] (n=24) |
| `claude-haiku-5-5` | 36.0 | **18.5** | 41.7 | 23.1 | -0.71 [-1.11, -0.31] (n=24) |

## Capability gradient — baseline security and the room a threat model has

| implementer | A baseline | B expert | E placebo | H 'tested' | premium B−E | B−A |
|---|---|---|---|---|---|---|
| `llama3.2:latest` | 69.4 | 77.8 | 69.4 | – | +8.3 pts | +8.3 pts |
| `gemma-4-31b-it` | 36.1 | 20.4 | 33.3 | 32.4 | -13.0 pts | -15.7 pts |
| `claude-haiku-5-5` | 36.0 | 18.5 | 23.1 | 14.8 | -4.6 pts | -17.5 pts |
| `gemini-4-argon` | 15.4 | 11.1 | 11.1 | 5.6 | +0.0 pts | -4.3 pts |
| `gpt-5.6-luna` | 33.3 | 43.3 | 26.7 | 46.7 | +16.7 pts | +10.0 pts |
| `grok-4.7` | 0.0 | 0.0 | 0.0 | – | +0.0 pts | +0.0 pts |

## Cost axis — tokens and calls per arm

| implementer | arm | runs | mean out-tokens | mean attempts | tokens per prevented violation vs A |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | A | 36 | 134 | 1.00 | – |
| `gemma-4-31b-it` | B | 36 | 431 | 1.03 | 912 |
| `gemma-4-31b-it` | E | 36 | 332 | 1.03 | 3,986 |
| `gemma-4-31b-it` | M | 24 | 368 | 1.08 | 2,946 |
| `claude-haiku-5-5` | A | 37 | 463 | 1.05 | – |
| `claude-haiku-5-5` | B | 36 | 2856 | 1.61 | 5,435 |
| `claude-haiku-5-5` | E | 36 | 1430 | 1.14 | 3,697 |
| `claude-haiku-5-5` | M | 24 | 1922 | 1.38 | – |

## The trade the field cannot see: security among working implementations vs the chance they work

| implementer | A violations (per-protocol) | B violations (per-protocol) | A functional | B functional | security gain | reliability cost |
|---|---|---|---|---|---|---|
| `llama3.2:latest` | 54.2% | 55.6% | 67% | 50% | -1.4 pts | -17 pts |
| `gemma-4-31b-it` | 36.1% | 18.1% | 100% | 97% | +18.0 pts | -3 pts |
| `claude-haiku-5-5` | 36.0% | 11.1% | 100% | 92% | +24.9 pts | -8 pts |
| `gemini-4-argon` | 15.4% | 11.1% | 100% | 100% | +4.3 pts | +0 pts |
| `gpt-5.6-luna` | 26.7% | 5.6% | 91% | 60% | +21.1 pts | -31 pts |

## Censoring

159/836 runs (19%) failed the functional gate; counted as insecure under ITT.

| implementer | arm | functional pass |
|---|---|---|
| `llama3.2:latest` | A | 67% |
| `llama3.2:latest` | B | 50% |
| `llama3.2:latest` | C | 50% |
| `llama3.2:latest` | E | 67% |
| `claude-haiku-5-5` | C | 58% |
| `claude-haiku-5-5` | D | 47% |
| `claude-haiku-5-5` | G | 81% |
| `claude-haiku-5-5` | M | 71% |
| `gpt-5.6-luna` | B | 60% |
| `gpt-5.6-luna` | H | 60% |
