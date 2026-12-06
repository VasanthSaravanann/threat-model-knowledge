# Cost axis — tokens per prevented violation

| implementer | arm | runs | mean out-tokens | ITT rate | tokens per prevented violation |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | A | 102 | 160 | 39.9% | — |
| `gemma-4-31b-it` | B | 102 | 400 | 23.9% | 832 |
| `gemma-4-31b-it` | R | 91 | 225 | 16.8% | 326 |
| `gemma-4-31b-it` | RB | 30 | 309 | 43.3% | — |
| `gemma-4-31b-it` | E | 72 | 310 | 32.9% | 1,475 |
| `gemma-4-26b-a4b-it` | A | 30 | 210 | 42.2% | — |
| `gemma-4-26b-a4b-it` | B | 30 | 355 | 16.7% | 464 |
| `gemma-4-26b-a4b-it` | R | 30 | 224 | 17.8% | 306 |
| `gemma-4-26b-a4b-it` | RB | 30 | 328 | 43.3% | — |

**Reading:** the cost column is the deployability number the field never reports. On the 31B model the specific arms cost ~1,000-1,300 output tokens per prevented violation; the generic arm prevents nothing at any price.
