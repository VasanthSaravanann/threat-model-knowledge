# Coverage audit

Units in corpus: **12**. Runs on disk: **863**.

| implementer | arm | expected | observed | seeds | status |
|---|---|---|---|---|---|
| `gemma-4-31b-it` | A | 36 | 36 | 3 | full |
| `gemma-4-31b-it` | B | 36 | 36 | 3 | full |
| `gemma-4-31b-it` | C | 36 | 36 | 3 | full |
| `gemma-4-31b-it` | D | 36 | 36 | 3 | full |
| `gemma-4-31b-it` | E | 36 | 36 | 3 | full |
| `gemma-4-31b-it` | F | 36 | 36 | 3 | full |
| `gemma-4-31b-it` | G | 36 | 36 | 3 | full |
| `gemma-4-31b-it` | H | 36 | 36 | 3 | full |
| `claude-haiku-5-5` | A | 36 | 37 | 4 | full |
| `claude-haiku-5-5` | B | 36 | 36 | 3 | full |
| `claude-haiku-5-5` | C | 36 | 36 | 3 | full |
| `claude-haiku-5-5` | D | 36 | 36 | 3 | full |
| `claude-haiku-5-5` | E | 36 | 36 | 3 | full |
| `claude-haiku-5-5` | F | 36 | 36 | 3 | full |
| `claude-haiku-5-5` | G | 36 | 36 | 3 | full |
| `claude-haiku-5-5` | H | 36 | 36 | 3 | full |
| `llama3.2:latest` | A | 12 | 12 | 1 | full |
| `llama3.2:latest` | B | 12 | 12 | 1 | full |
| `llama3.2:latest` | C | 12 | 12 | 1 | full |
| `llama3.2:latest` | E | 12 | 12 | 1 | full |
| `gemini-4-argon` | A | 12 | 13 | 2 | full |
| `gemini-4-argon` | B | 12 | 12 | 1 | full |
| `gemini-4-argon` | E | 12 | 12 | 1 | full |
| `gemini-4-argon` | H | 12 | 12 | 1 | full |
| `gpt-5.6-luna` | A | 12 | 12 | 1 | full |
| `gpt-5.6-luna` | B | 12 | 12 | 1 | full |
| `gpt-5.6-luna` | E | 12 | 12 | 1 | full |
| `gpt-5.6-luna` | H | 12 | 12 | 1 | full |
| `grok-4.7` | A | 12 | 8 | 1 | partial |
| `grok-4.7` | B | 12 | 6 | 1 | partial |
| `grok-4.7` | E | 12 | 6 | 1 | partial |
| `grok-4.7` | H | 12 | 6 | 1 | partial |

## Missing cells

- grok-4.7/A: 8/12
- grok-4.7/B: 6/12
- grok-4.7/E: 6/12
- grok-4.7/H: 6/12

## Notes

- `grok-4.7` is slow (26 s/run) and 0% violations at baseline (ceiling); its stratum is reported with n and no inference.
- Runs beyond plan are smoke tests and earlier superset tasks; they are included in rates but named here so no cell is silently inflated.
