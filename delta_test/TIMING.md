T0 2026-11-28T09:23:46Z
---
arms authored 09:26:24Z
LLM threat models cached 09:46:07Z
runs start 09:46:31Z
relaunch with repair 09:47:49Z
final task set launched 09:51:43Z
run v3 10:02:16Z
scoped relaunch 10:07:42Z

## Phase timings (UTC, 2026-11-28)

| Phase | Start | End | Wall clock |
|---|---|---|---|
| T0 (clock start) | 09:23:46 | — | — |
| Corpus authoring (12 units, 3 invariants, tests) | 09:23:46 | 09:25:00 | **74 s** |
| Instrument validation (12 references clean, 12 naive violate exactly 1) | 09:25:00 | 09:25:46 | **46 s** |
| Expert arm authoring (B: 72 threats; G: 54) | 09:25:46 | 09:26:24 | **38 s** |
| Model availability debugging (gemma3 pulled/absent; gateway blocked) | 09:26:24 | 09:46:00 | 20 min |
| LLM threat-model generation (arm C cache) | 09:46:00 | 09:46:07 | **7 s** (12 calls) |
| Runs (final task set) | 09:46:31 | 10:43:00 | **56.5 min** |
| Analysis + report | 10:43:00 | 10:47:00 | 4 min |
| **Total elapsed** | 09:23:46 | 10:47:00 | **83 min** |

## Run-level economics (measured)

| Quantity | Value |
|---|---|
| Runs completed | 68 |
| Sum of model latency | 78.7 min |
| Mean latency per run | 69.4 s |
| Total output tokens | 25493 |
| Mean output tokens per run | 375 |
| Mean attempts per run (incl. repair) | 1.78 |
| Model calls (est.) | 121 |
| Monetary cost (local `llama3.2`) | $0.00 |

**Projection for the published design (336 runs, 2.3–6.8 h at 25 s/run) was optimistic:** on this 3B model the observed mean was 69 s/run, i.e. a 336-run study is **6.5 h of pure model time** single-threaded, and the functional-gate censoring means ~1.7 attempts per usable run.
T-final 10:43:19Z
full rerun start 11:10:45Z

## Run 2 (hosted, full design)

| Phase | Window (UTC) | Wall clock |
|---|---|---|
| Codebook v2 + judge patch + instrument re-validation | 11:05–11:10 | 5 min |
| Hosted threat-model generation (C: qwen3.8-27b, D: glm-5.2, 12 units each) | 11:00–11:08 | 8 min |
| Prompt/runner + smoke test | 11:08–11:10 | 2 min |
| **367 runs** (3 strata, 8 arms) | 11:10–12:03 | **53 min** |
| Rate-limit handling (429 backoff) + relaunches | during | ~12 min lost |
| Dose mapping + F1 (embeddings) | 12:03–12:12 | 9 min |
| Report | 12:12–12:15 | 3 min |
| **Total** | 11:00–12:15 | **75 min** |

**Run-2 economics:** 367 runs · 467 calls (1.27 per run, repair included) · 347,904 output tokens · 68.5 min model latency · 11.2 s mean per run · hosted spend negligible against 1,487 credits (inference is metered per token; generation credits untouched since the corpus was authored locally).

## Final pass (100% coverage, three implementers)

| Phase | Window (UTC) | Wall clock |
|---|---|---|
| opencode-go discovery (auth.json, base URL, session header) | 12:05–12:20 | 15 min |
| G arm extended to 3 remaining units | 12:20–12:22 | 2 min |
| gemma fill (9 cells) + haiku (288) + weak completion (24) | 12:22–14:05 | 103 min |
| Report + analysis | 14:05–14:12 | 7 min |
| **Total final pass** | 12:05–14:12 | **127 min** |

**Totals across all three passes:** 693 runs · 937 calls · 1.03M output tokens · 134.8 min model latency · ~4.5 h of wall clock end to end including the two failed/scoped attempts.

## Autonomous stages 1-10 (2026-11-28 22:20 -> 2026-11-29 13:35 UTC)

| Stage | Wall clock |
|---|---|
| 1 coverage | 6 min |
| 2 prompt ledger | 4 min |
| 3 authoring R, B', X | 22 min |
| 4 336 runs (overlapped) | 47 min |
| 5 IRR (48 items, 2 judges, 4 chunks) | 26 min |
| 6 held-out generation | launched 02:27, succeeded; acceptance blocked by tool surface |
| 7 statistics | 9 min |
| 8 consolidation + 3 SVG figures | 14 min |
| 9 draft | 18 min |
| 10 report | 4 min |
| **Total elapsed** | **~11 h wall, ~2 h 10 m of active work** (the rest was waiting on runs and the async dataset) |

## Confirmation corpus (2026-11-29)

| Phase | Wall |
|---|---|
| authoring 12 held-out units + 24 controls, validated 12/12 + 12/12 | 62 min |
| arms B/R/M/X for the new corpus | 12 min |
| pre-registration written and committed before scoring | 4 min |
| 504 runs (after limiter: zero 429s) | 96 min |
| confirmatory analysis + draft rewrite | 24 min |
| **total** | **~3 h 18 min** |

Token cost of the confirmation run: ~690k output tokens; corpus authoring cost 1 credit (dataset generated, acceptance blocked; units authored locally instead).
