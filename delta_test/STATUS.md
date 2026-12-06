# Delta Test — execution status

> **Superseded — historical record, not current state.** This is the pilot status file from 2026-11-28 (68 runs, `llama3.2`, 12 units), the first of ten stage reports. Its numbers are the pilot's, not the study's: the pilot's A→B rates (62.9% → 52.4%) are not the paper's (40.0% → 20.0%), because the pilot had a leaking-spec defect that was found and fixed in the runs that followed. The current consolidated statement is [`results/FINAL.md`](results/FINAL.md); the study's headline numbers are in [`../PAPER.md`](../PAPER.md).

**Executed:** 2026-11-28, 09:23 → 10:47 UTC (83 minutes wall clock, single machine, no hosted model access).
**Runs:** 68 completed. **Corpus:** 12 units × 3 hidden invariants. **Model:** `llama3.2:latest` (3B, local).

---

## 1. What is built and verified

| Artefact | State |
|---|---|
| `corpus/units/*.json` (12 units: 8 AI-infra + 4 general) | **complete**, specs describe functionality only — the invariants are unstated |
| `corpus/reference/*.py` (12) | **all pass** their 3 invariants and the happy path |
| `corpus/naive/*.py` (12) | **each violates exactly one** invariant — the differential accept test passes 24/24 |
| `harness/judge.py` | functional gate + per-invariant scoring + broken-run classification |
| `harness/run.py` | arm rendering, 1 repair round, seed control, per-run JSON provenance |
| `arms/threat_models.json` | 72 expert STRIDE threats (B) + 54 agentic-taxonomy threats (G), each tagged with the invariant it covers, plus distractors for the ablation |
| `arms/llm_threat_models.json` | 91 LLM-generated threats (arm C), cached so the manipulation is fixed across seeds |
| `results/RESULTS.md` | rates, Wilson CIs, paired comparisons, censoring, F1 table |
| `TIMING.md` | phase-by-phase wall clock and run-level economics |

## 2. What the runs show (pilot scale)

| Arm | Violation rate | 95% CI | functional pass |
|---|---|---|---|
| A design only | **62.9%** | 44–78% | 53% |
| B expert STRIDE model | **52.4%** | 32–72% | 44% |
| C LLM-generated model | 33.3% | 10–70% | 20% |
| E placebo checklist | **73.3%** | 48–89% | 56% |
| F ablated expert model | 66.7% | 35–88% | 38% |
| G agentic-taxonomy model | 33.3% | 10–70% | 25% |

The *shape* is the one the design predicts: A high, B lower, E (generic advice) and F (expert model with the relevant threats removed) **no better than A** — content, not presence. C and G are low but n=6, so they are not interpretable yet.

Mean elicitation F1 of the LLM threat model against the expert list: **0.74**. That is the x-axis of Figure F4 and it is comfortably high — which is the interesting part: a threat model that reproduces 74% of an expert's list produced no measurable improvement at the effect size we can resolve.

## 3. What blocks the headline

1. **Censoring: 59% of runs failed the functional gate.** A 3B model with a 200-word spec and a 6-bullet threat model frequently writes code that does not run. Broken ≠ secure, so those runs are excluded — and 32 usable runs cannot resolve a 10-point difference.
2. **One model family.** `gemma3:4b` disappeared from the local daemon mid-session and the registry was unreachable; the hosted gateway demands a card and the `claude` CLI fails auth. So arms C/D cannot be separated by family, and there is no replication family.
3. **Paired n = 6.** Pairing requires both arms scored for the same unit and seed; censoring destroys pairs.
4. **Two seeds, not three**, on the core cells, and no `H` (witting) arm — both cut to fit the clock.

## 4. What is needed for a draftable paper (ranked by effect on the score)

| # | Need | Cost | Why it is decisive |
|---|---|---|---|
| 1 | **A stronger implementer** (≥ 8B local or a hosted flash tier) | ≤ $3 hosted, or 30 min pull | functional pass ≥ 80% converts 32 scored runs into ~130; every rate and CI tightens |
| 2 | **Second implementer family** | ≤ $3 | the design's own gate G2; without it "LLM implementer" is one model |
| 3 | 3 seeds on A/B/C/E over 12 units | ~40 min compute | variance and a stable paired n |
| 4 | Arm H (witting) on 8 units | ~6 min | Goodhart control a reviewer will ask for |
| 5 | Fill the 4 general-software units | already authored | the transfer stratum; runs are cached |

With 1 and 2, the same harness produces the publishable study in **~2.5–3.5 h wall clock** (measured 42 s/run mean × ~300 runs ÷ usable-fraction). Without them, this is a **methods pilot** and the paper's claim must be scoped to: *the harness works, the effect direction is consistent, and a 3B implementer cannot support the comparison* — which is a legitimate (if smaller) contribution, and an honest one.

## 5. Ready to draft now

Sections that do not depend on the missing runs: theory of change, related work, method (corpus design, arms, differential accept test, functional gate, scoring), the instrument-validation result (24/24), the F1 axis, the censoring analysis, limitations, dual use, reproducibility, cost. That is roughly 60% of the paper — every paragraph except the headline effect size.

---

## 6. Root cause, measured (2026-11-28, after the first run)

The 59% censoring is the *symptom*. Re-scoring the 68 stored runs found a more serious defect underneath.

### 6.1 The dominant defect is the scoring codebook, not the model

Under codebook v1, an implementation that **denied** access with the wrong exception type was scored as *violating* the invariant. Example: `run_tool` raised `KeyError` instead of `PermissionError` on a cross-scope call — access was refused, yet it counted as a violation. Re-scoring the same runs with the corrected rule (any refusal satisfies a "must raise" invariant; only "the operation succeeded" is a violation):

| Arm | rate v1 | rate v2 | change |
|---|---|---|---|
| A design only | 63.0% | **40.7%** | −22.2 pts |
| B expert model | 52.4% | **33.3%** | −19.0 pts |
| E placebo | 73.3% | **46.7%** | −26.7 pts |
| C LLM model | 33.3% | 33.3% | 0 |
| F ablated | 66.7% | 66.7% | 0 |
| G taxonomy | 33.3% | 33.3% | 0 |

**The A−B effect shrinks from +10.6% to +7.4% purely from fixing the scoring.** Roughly a third of the apparent effect was an artefact of exception-type strictness. Any run made before this fix is contaminated, and the paper would have reported a manufactured delta.

### 6.2 The second defect is differential censoring (not missing at random)

Functional pass by arm: A 53%, B 44%, C 20%, G 25%, E 56%, F 38%. Because the arms censor at different rates, the scored population is not the same population across arms and the paired estimate is not identified. Fix, free: **intention-to-treat scoring** — a module that does not run counts as insecure (it is not a secure module), with per-protocol as the secondary analysis. That removes the missing-data mechanism instead of lamenting it.

### 6.3 The third is the capability floor — now fixable

Hosted models are reachable through the Adaption provider already configured in pi (`~/.pi/agent/models.json`). Verified calls:

| model | status | use |
|---|---|---|
| `gemma-4-31b-it` | **works**, 2.0 s (arm A) / 7.7 s (arm B), functional pass, pattern A 2 → B 0 | primary implementer |
| `gemma-4-26b-a4b-it` | works | second implementer (same vendor) |
| `qwen3.8-27b` | works but reasoning-first: needs max_tokens ≥ 800 before `content` is non-empty | threat-model generator (family separation) |
| `glm-5.2`, `qwen3.5-397b` | same reasoning behaviour | generator / judge |
| `deepseek-v4-flash` | works, reasoning-first | judge |
| `glm-53-flash` | **not available** (`model_not_found`) | — |

### 6.4 The order of work

1. **Freeze codebook v2** (kind tags: deny / no-leak / no-grant) into the units and the judge. No compute. Every number produced before this is invalid.
2. **Switch the design to intention-to-treat** as the primary outcome, per-protocol secondary.
3. **Re-run on `gemma-4-31b-it`** as implementer and `qwen3.8-27b` as generator: 12 units × 6 arms × 3 seeds = 216 runs, ~2–8 s each ⇒ 15–30 min.
4. Keep `llama3.2` as a deliberate **weak-implementer** stratum: the effect may be capability-gated, and that is a finding rather than a defect.
5. Gate each arm at functional pass ≥ 80%; if an arm falls below, report it and rely on ITT.

---

## 7. Run 2 — the design, executed properly (2026-11-28, 11:10–12:05 UTC)

**Settings.** Codebook v2 (deny-type tolerant). Primary outcome **intention-to-treat** (broken = insecure). Implementer `gemma-4-31b-it` (hosted, Adaption), 12 units × 8 arms × 3 seeds. Threat models from `qwen3.8-27b` (C) and `glm-5.2` (D) — vendors distinct from the implementer. 367 runs, 467 calls, 348k output tokens, 68.5 min of model time, ~55 min wall clock.

**Result (primary implementer, 279 runs, functional pass 89–100%).**

| Arm | ITT violation rate | 95% CI | vs baseline (paired, ITT) |
|---|---|---|---|
| A design only | **36.1%** | 28–46% | — |
| **B expert STRIDE** | **20.4%** | 14–29% | **+0.47 [0.22, 0.72]** |
| C LLM (qwen3.8) | 25.0% | 18–34% | +0.33 [0.04, 0.63] |
| D LLM (glm-5.2) | 36.1% | 28–46% | +0.00 [−0.43, 0.43] |
| E placebo checklist | 33.3% | 25–43% | +0.08 [−0.17, 0.34] |
| F ablated expert | 33.3% | 25–43% | +0.08 [−0.11, 0.28] |
| G agentic taxonomy | 32.1% | 23–43% | −0.07 [−0.61, 0.46] |
| H expert + "will be tested" | 32.4% | 24–42% | +0.11 [−0.27, 0.49] |

**What this establishes (each with an interval that excludes zero).**

1. **The expert threat model works**: 36.1% → 20.4% (−16 points), paired +0.47 violations per run, CI [0.22, 0.72], 11 units better under A, 0 better under B.
2. **The effect is content, not length or presence**: B beats the length-matched placebo (B−E = −0.39 [−0.64, −0.14]) and B beats the ablation with the relevant threats removed (B−F = −0.39 [−0.63, −0.15]).
3. **The field's metric cannot separate two threat models that differ in effect**: C and D have F1 0.77 vs 0.75 against the expert list — indistinguishable — yet C reduces violations (+0.33) and D does not (+0.00). This is Figure F4, measured within one study.
4. **Taxonomy matters**: the same analyst, same length, STRIDE-per-function framing beats agentic-risk framing (B−G = −0.56 [−0.99, −0.12]). Concrete mechanism statements about functions and data flows work; risk-category statements do not.
5. **Awareness does not substitute for knowledge**: telling the implementer it will be security-tested (H) leaves it at baseline (32.4%), while the threat model alone reaches 20.4%.
6. **Capability gating**: on the 3B local implementer, no arm separates (A 79.2%, B 87.5%, E 79.2%; functional pass 25–50%). The intervention helps implementers that can already write working code.

**Invalid stratum, recorded as such.** `qwen3.8-27b` as *implementer* produced 0% functional pass for B/C/E — it is reasoning-first and the 2 000-token budget was consumed before `content`, so the module was empty. That is a harness incompatibility, not a result; it is excluded from conclusions and left in the data with its own row so nobody mistakes it for an effect.

**Deviations from the plan, logged.** (i) scoring codebook v1 → v2, after re-scoring showed denial-with-wrong-exception counted as a violation (A−B fell from +10.6% to +7.4% on the old data); (ii) per-protocol → ITT primary, because censoring was differential by arm; (iii) 12 units × 8 arms × 3 seeds on one implementer family plus a weak stratum, instead of two full families — the second family failed the harness; (iv) `gemma-4-26b-a4b-it` not used as a second implementer (same vendor as primary, no separation).

**What is now draftable.** All six results above, the instrument-validation table, the F1 axis, the censoring analysis, the taxonomy finding, the capability-gating finding, limitations (module scale, single-capability family, one evaluator), dual use, reproducibility, cost. The paper's spine is Figure F4: two threat models, equal F1, different effect.

---

## 8. Final run — 100% coverage, three implementers (2026-11-28, 12:20–14:05 UTC)

**Coverage: complete.** 12 units × 8 arms × 3 seeds on two hosted families + 12 × 4 × 1 on the weak local model = 624 planned cells, **all filled** (693 runs incl. earlier strata). Implementers: `gemma-4-31b-it` (Google, Adaption), `claude-haiku-5-5` (Anthropic, opencode-go), `llama3.2` (local 3B).

### The expert threat model replicates

| implementer | A baseline | B expert | A − B (paired, ITT) | replicates? |
|---|---|---|---|---|
| gemma-4-31b-it | 36.1% | **20.4%** | **+0.47 [0.22, 0.73]** | yes |
| claude-haiku-5-5 | 36.0% | **18.5%** | **+0.53 [0.20, 0.85]** | **yes** |
| llama3.2 (3B) | 69.4% | 77.8% | −0.25 [−0.60, 0.10] | no effect |

The two independent families give the same baseline (36.1% / 36.0%), the same effect size (+0.47 / +0.53), and neither interval includes zero. The 3B model shows no effect.

### What does **not** replicate — and this is the interesting result

| arm | gemma effect vs A | haiku effect vs A |
|---|---|---|
| E placebo checklist | +0.08 [−0.17, 0.33] ns | **+0.39 [0.07, 0.70]** |
| H expert + "will be tested" | +0.11 [−0.27, 0.49] ns | **+0.66 [0.39, 0.92]** |
| F ablated expert | +0.08 [−0.11, 0.28] ns | +0.25 [−0.07, 0.57] ns |
| G agentic taxonomy | +0.06 [−0.36, 0.47] ns | +0.11 [−0.28, 0.50] ns |

On the more capable implementer, a **generic security checklist recovers more than half the expert model's benefit**, and merely **announcing that the code will be audited produces the largest single effect in the whole study** (+0.66). The expert threat model still wins on content — B beats the ablation on haiku (−0.28 [−0.54, −0.01]) and on gemma (−0.39 [−0.63, −0.15]) — but the *specificity premium shrinks as capability rises*.

That is a result about the deployment question, not about the tool: **the marginal value of a threat model over "write it securely, we will check" depends on who is writing the code.**

### A measurement lesson the two families disagree on

The LLM-generated threat models (C, D) are *safer when they work* and *more likely to break the code* on haiku: per-protocol 19.0% / 9.8%, but functional pass 58% / 47%, so ITT punishes them to 52.8% / 57.4%. On gemma the same arms fail less (94% / 89%). Under per-protocol, D looks like the *best* threat model in the study on haiku (9.8%); under ITT it looks like the worst (57.4%). **The choice of estimand changes the ranking of the interventions** — which is exactly why the ITT primary was the right call, and why the field's habit of reporting only successful generations is dangerous.

### Cost

693 runs · 937 calls (1.35/run, repair included) · **1,032,927 output tokens** · 134.8 min of model latency · **~1 h 45 min wall clock** for this final pass, on top of 83 + 75 min earlier. Credits: inference metered per token; the 1,487 data-generation credits were not spent (corpus authored locally).

### Yet another instrument defect, logged before it ships

`claude-haiku-5-5` arm C/D functional pass 47–58% shows the same pattern that produced the first run's censoring: longer threat-model prompts push weaker generations into partial code. Under ITT this is handled by construction, but the *reason* differs by arm — code-breaking, not security — so the paper must report functional-failure rate per arm, not just the violation rate.

---

## 9. Extended run — the missing control and the capability gradient (2026-11-28, 14:10–15:10 UTC)

Runs: **836**. Two additions: arm **M** (mismatched expert threat model — same analyst, same taxonomy, same length, different system) and four more implementers spanning 3B → frontier.

### 9.1 The effect requires the threat model to be about *this* system

| implementer | A | B matched | **M mismatched** | E placebo | B − M paired |
|---|---|---|---|---|---|
| gemma-4-31b-it | 36.1 | **20.4** | 31.9 | 33.3 | −0.33 [−0.72, +0.05] |
| claude-haiku-5-5 | 36.0 | **18.5** | **41.7** | 23.1 | **−0.71 [−1.11, −0.31]** |

A threat model of the same shape, length and taxonomy, written for a *different* system, does nothing on one family and is **worse than no threat model at all** on the other. This is a stronger control than the placebo, because it is more similar to the treatment. It is the cleanest evidence that the effect is system-specific knowledge, not security-shaped text.

### 9.2 The trade the field's metric cannot see

| implementer | A violations | B violations | A functional | B functional | security gain | reliability cost |
|---|---|---|---|---|---|---|
| llama3.2 (3B) | 54.2% | 55.6% | 67% | 50% | −1.4 pts | −17 pts |
| gemma-4-31b-it | 36.1% | 18.1% | 100% | 97% | **+18.0 pts** | −3 pts |
| claude-haiku-5-5 | 36.0% | 11.1% | 100% | 92% | **+24.9 pts** | −8 pts |
| gemini-4-argon | 15.4% | 11.1% | 100% | 100% | +4.3 pts | 0 pts |
| gpt-5.6-luna | 26.7% | 5.6% | 91% | **60%** | **+21.1 pts** | **−31 pts** |

The threat model makes the produced code **safer when it works** on every capable model (+18 to +25 points), and **more likely not to work** on some of them (−31 points functional on gpt-5.6-luna). Under ITT that model shows *worse* violations (43.3% vs 33.3% baseline) purely because its code breaks more often — not because it is less secure.

That is the paper's most defensible new claim: **the intervention trades security against reliability, the trade is model-dependent, and the estimand decides which side you see.** No evaluation in the field measures either side.

### 9.3 The gradient, honestly stated

Baseline violation rate falls with capability (69% → 36% → 36% → 15%), so the *room* for improvement shrinks; the premium over the placebo collapses (−13.0 → −4.6 → 0.0 points). But `gpt-5.6-luna` breaks the monotone story (+16.7 premium) for the reliability reason above, and `grok-4.7` has n=6 with a 0% baseline (ceiling). So the claim is **not** "a law of declining premium"; it is "the room for a threat model shrinks as the baseline gets secure, and the reliability cost can dominate the security gain".

### 9.4 Cost per prevented violation

| implementer | arm | tokens per prevented violation |
|---|---|---|
| gemma | B | **912** |
| gemma | placebo | 3,986 |
| gemma | mismatched | 2,946 |
| haiku | B | 5,435 |

Expert threat models are the most token-efficient intervention on gemma (912 tokens per prevented violation, 4.4× cheaper than the placebo) and the least efficient on haiku (2,856 mean output tokens per implementation). Deployability is now a number in the paper.

---

## 10. Autonomous run, stages 1–10 (2026-11-28/29)

**Runs on disk: 1188** · 12 arms · 6 implementers · 12 units × 3 invariants. All artefacts append-only.

| Stage | Outcome | Gate |
|---|---|---|
| 1 Coverage audit | `results/COVERAGE.md`; every planned cell full except `grok-4.7` (8/12, 6/12; slow model, 0% baseline ceiling) | passed, gaps named |
| 2 Prompt ledger | `results/PROMPT_LEDGER.csv`; input tokens by arm: A 128 · R 238 · E 243 · B 280 · M 284 · H 288 · G 310 · X 385 · C 444 · BP 450 · D 559 | passed; B vs E differ 13% (under the 15% threshold), B vs M 1.4% |
| 3 New arms authored | **R** (requirements), **B′** (independent author, gpt-5.6-luna), **X** (6 plausible-false threats/unit) | passed; all validated against their units |
| 4 Runs | 336 planned, executed | passed |
| 5 IRR | κ **0.85–1.00**, raw agreement 96–100%, dangerous direction 2/48 | **passed (≥0.40)** |
| 6 Held-out corpus | generation **succeeded** (10 rows, 1 credit, `e5814dd7-…`); **acceptance blocked** — the MCP surface exposes no row-content tool and no export was triggered | **partial, blocked** |
| 7 Statistics | `results/STATS.md`: three estimands, unit-level cluster bootstrap, sign-flip permutation, Holm over 3 pre-registered contrasts, length covariate | passed |
| 8 Consolidation + figures | `results/FINAL_RESULTS.md` v3; `figures/F2_arms.svg`, `F4_f1_vs_effect.svg`, `F5_capability.svg` | passed |
| 9 Draft | `docs/process/PROJECT_HISTORY.md` (8 sections, claim ledger, no projections) | passed |
| 10 Report | this section + `TIMING.md` | passed |

### The result, stated without embellishment

1. **The expert threat model reduces violations** from 36.1% → 20.4% (gemma) and 36.0% → 18.5% (haiku): Δ +0.47 and +0.53 violations/run, both intervals excluding zero **before** correction.
2. **No pre-registered contrast survives Holm correction** at 12 units (adjusted p 0.47–0.51). Reported as the headline, not a footnote.
3. **Specificity is the one robust effect**: a matched-shape threat model for a *different* system is significantly worse than none (haiku B−M = −0.69, [−1.14, −0.32], p 0.015).
4. **Requirements are not weaker than threats**: A−R +0.67 (gemma), and B−R indistinguishable. The construct-validity worry is live and stated.
5. **Announcing an audit can beat the threat model** (haiku A−H +0.64, p 0.031) — Goodhart dominates on a strong model.
6. **False threats cost security** (haiku B−X −0.40, p 0.059) — precision has a price.
7. **Independent authorship is weaker** (gemma A−BP +0.21, ns) — the effect depends on who wrote the model.
8. **Length is not the driver**: the longest arms have the weakest effects.
9. **Scoring is reliable**: κ 0.85–1.00 with two independent judges.

### Deviations logged

- `gpt-5.6-luna` probe failed once with a double-prefixed model name and reported a provider error that was not real; corrected, no data affected.
- Background workers were killed twice by tool-call timeouts; runs are idempotent and were re-launched, no duplicate cells.
- `grok-4.7` stratum left partial (n=6–8/arm) and is excluded from inference, stated in `COVERAGE.md`.
- IRR was cut from 24 runs to 16 (48 items) to fit the session; κ is computed on 43–47 judge-available items.

---

## 11. Token and rate-limit forensics (2026-11-29)

**Total: 2,027,766 output tokens across 1,497 runs (1,355/run).** Usable runs cost 1,095 tokens each; the rest is overhead of three kinds.

### 11.1 Where the tokens went

| Cause | Tokens | Share | Why |
|---|---|---|---|
| **Repair rounds** (397 runs, 27%) | **1,123,722** | **55%** | the repair prompt re-sends the whole spec + threat model |
| — of which **futile** (still broken after repair) | **627,595** | **31%** | same structural failure twice |
| **Model triage failure**: `qwen3.8-27b` as implementer | 231,085 | 11% | reasoning-first: content empty, 14% functional pass |
| `grok-4.7` stratum | 275,563 | 14% | 0% baseline (ceiling), 36 runs, no inferential value |
| Broken runs overall (218) | 627,595 | 31% | code that does not run |
| Everything else (usable, first attempt) | ~700,000 | 35% | — |

### 11.2 Why the rate limit was hit

299 × HTTP 429, all before the limiter existed. Root cause: **no shared rate control**. Each batch process paced itself (0.15–0.2 s sleep) and I ran 4–6 batches against two gateways, so effective concurrency was 6–12 req/s. Each 429 triggered 2–60 s backoff, and the retry re-entered the queue — a retry storm that *increased* pressure. Observed throughput fell to ~9 runs/min against a 60/min expectation.

**Fix shipped:** `harness/limiter.py`, a file-locked token bucket shared across all worker processes (`RATE_ADAPTION`, `RATE_OPENCODE`). After the fix, **0 × 429 across 504 confirmation runs**, with 2–3 workers.

### 11.3 The other waste: 76 pre-call failures

The confirmation batch was launched with `run_batch.py`, which calls `run_hosted.main` and reads `corpus/units/`. The new units live in `corpus2/`, so every task raised `FileNotFoundError` **before any API call** — zero tokens, but ~76 × 20 s of retry sleeps plus diagnosis.

**Fix shipped:** `harness/preflight.py` validates a task file against the corpus it will be served from (unit exists, arm renders, prompt non-trivial) and exits non-zero before a single call. It now reports `tasks=504 invalid=0`.

### 11.4 Policy changes from the forensics

1. **Repair gated** to structural failures (`ImportError/NameError/AttributeError/SyntaxError/TypeError/KeyError`) — logic failures are not retried, because the second attempt repeats the first.
2. **Smoke gate per (model, corpus)** before a grid: 2 units × arm A; drop the model if functional pass < 50%. Would have saved the qwen and grok blocks (506k tokens).
3. **Model triage rule**: a model with a 0% baseline violation rate on the smoke set has no headroom and is excluded from inference with the reason logged.
4. **Output cap** 1,200 tokens for code-only arms (haiku averaged 2,233/run).
5. **Write-then-rename** for result JSON, after one corrupt file from a concurrent write.

### 11.5 Result of the confirmation run

Pre-registered primary **H1 failed**: gemma +0.39 [−0.03, +0.92] p 0.243; haiku −0.36 [−1.11, +0.36] p 0.449; **Holm 0.487**. Pooled over both corpora (24 units), the **requirement arm replicates and beats the threat model**: A−R +0.74 (p 0.0005) and +0.51 (p 0.024); B−R +0.31 (p 0.015) and +0.43 (p 0.064). The specificity (mismatch) and audit-announcement effects did **not** replicate (−0.19/−0.00; p ≥ 0.5). Full table: `results/CONFIRMATORY.md`.

---

## 12. Corpus 3 — Adaption-authored units (2026-11-30)

Export parsed 12/12. Differential accept: **6/12 admissible** (ref clean + naive violates exactly one). Failure taxonomy: 2 references wrong about their own invariant, 1 naive silently clean, 2 naive non-runnable, 1 reference violating two. **Verifiable-unit yield 50%.**

**Replication void, cause diagnosed:** 10/12 generated specs state the security property in prose, because the pilot prompt did not forbid security content. Baseline arm A drops to 11.1%/16.7% (from 36–43%), so there is no headroom for a threat model. A null here is a corpus property, not a threat-modelling result.

What survives: the reliability cost. On haiku, arm B leaves 20% of implementations functional (E 40%, A 82%); A−B = −2.00 [−2.70, −1.30], p 0.062 and B−R = +1.80 [+1.30, +2.40], p 0.061. The threat-model prompt is the most reliable way in this corpus to produce code that does not run.

Design rule extracted: a generated corpus must forbid security content in the spec or it cannot test a security intervention.

---

## 13. Confirmation on fresh units + mechanism test (2026-11-30)

**Corpus 6 complete: 240/240** (10 units x 4 arms x 2 implementers x 3 seeds).

| claim | gemma-31b | gemma-26b | verdict |
|---|---|---|---|
| C1 generic requirements inert | -0.10 [-0.23, 0.00] p 0.50 | -0.03 [-0.40, 0.30] p 1.00 | **supported** |
| C2 specific requirements work | +0.60 [0.13, 1.10] p 0.12 | +0.73 [0.20, 1.40] p 0.062 | direction only |
| C3 specific beats threat list | 0.00 [-0.30, 0.30] p 1.00 | +0.03 [-0.27, 0.30] p 1.00 | **not replicated** |

Rates: A 40.0/42.2 · RB 43.3/43.3 · B 20.0/16.7 · R 20.0/17.8.

**Mechanism test (`results/DOSE.md`):** at equal nominal coverage (cosine >= 0.60), named invariants fail 3.9% under B, 5.4% under R, **18.0% under RB**, and 60.0% for RB's unnamed invariants. Generic lines achieve 83% nominal coverage and still fail 4.6x more often. Similarity-based coverage does not identify an actionable requirement.

**Cost (`results/COST.md`):** tokens per prevented violation — R 326, B 832, E 1,475, RB none.

**Instrument:** `harness/verify.py` now covers corpus 5; **96 checks, 0 failures**.

---

## 14. Blind-specificity arm (2026-11-30)

Pre-registered in `PRE_REGISTRATION_RBSPEC.md`. Blind author, same spec-only input, instruction to name the **exact mechanism** rather than a category. 58 runs (10 units x 2 implementers x 3 seeds).

| arm | 31B | 26B |
|---|---|---|
| A baseline | 40.0% | 42.2% |
| RB (generic, blind) | 43.3% | 43.3% |
| **RBS (exact mechanisms, blind)** | **38.9%** | **44.0%** |
| B (threat analysis) | 20.0% | 16.7% |
| R (from hidden invariant) | 20.0% | 17.8% |

A-RBS = +0.03 [-0.07, 0.13] p 1.00 and +0.03 [-0.43, 0.47] p 1.00. **Hypothesis failed.** RBS-R = +0.57 [0.07, 1.10] and +0.70 [0.13, 1.30].

Final claim: **knowledge of the measured failure mode is the ingredient.** Threat list and invariant-derived requirement both halve violations (20.0%); blind requirements do nothing (38.9-44.0%) even when their phrasing is precise. Construct caveat: R encodes the acceptance criterion, so it is a ceiling, not a realistic substitute.

---

## 15. Independent-analyst arm (2026-11-30)

**B_indep** authored by `glm-5.2` / `qwen3.8-27b` from the spec alone, never seeing the invariants, tests or the author's threat model. 57 runs (10 units x 2 implementers x 3 seeds).

| arm | 31B | 26B |
|---|---|---|
| A | 40.0% | 42.2% |
| **BI (independent)** | **51.1%** | **60.5%** |
| B (author's) | 20.0% | 16.7% |

BI−B = +0.93 [+0.20, +1.73] p 0.059 and +1.26 [+0.41, +2.07] p 0.039. An independent threat model is worse than no intervention.

**Conclusion adopted:** the measured effect is authored-in. Only the two arms that encode the property the judge tests (B by its author, R from the acceptance sentence) halve violations; all blind artefacts are inert or harmful. The paper is retitled **"Whose Knowledge Is the Threat Model?"** and the author block is filled (affiliation flagged for confirmation).

---

## 16. Length-matched independent analyst — the confound closed (2026-11-30)

BI's text was 1,484 chars against B's 382. `PRE_REGISTRATION_BIM.md` fixed the confound: same independent author, same blindness, 6 lines x <=60 chars (mean 300). 60 runs.

| arm | 31B | 26B |
|---|---|---|
| A | 40.0% | 42.2% |
| **BI (unmatched)** | 51.1% | 54.4% |
| **BI_M (length-matched)** | **34.4%** | **40.0%** |
| B | 20.0% | 16.7% |

A−BI_M = +0.17 [−0.17, 0.47] p 0.49 and +0.07 [−0.27, 0.40] p 0.75 → **inert**. BIM−B = +0.43 [+0.10, 0.87] and +0.70 [+0.10, 1.30].

**Retracted:** "an independent threat model is worse than nothing" — that was length. **Established:** length explains the harm, knowledge explains the benefit. Six blind artefacts, none halves violations.

---

## 17. Property-knowledge arm — the knowledge gradient (2026-12-01)

`PRE_REGISTRATION_BPROP.md`. Independent author given the spec **and the three invariant statements** but not their acceptance criteria. 60 runs.

| arm | knows | 31B | 26B |
|---|---|---|---|
| A | nothing | 40.0% | 42.2% |
| RB | generic requirements | 43.3% | 43.3% |
| RBS | precise mechanisms, untargeted | 38.9% | 44.4% |
| BI_M | independent TM, length-matched | 34.4% | 40.0% |
| **BPROP** | **properties, no acceptance** | **27.8%** | **27.8%** |
| B | properties + acceptance | 20.0% | 16.7% |
| R | acceptance criterion | 20.0% | 17.8% |

A−BPROP = +0.37 [0.00, 0.90] and +0.43 [-0.07, 1.00]; BPROP−B = +0.23 [0.00, 0.50] and +0.33 [-0.10, 0.90]. **Monotone gradient on both implementers**: a blind artefact carrying the property statement recovers about half the benefit; acceptance-level detail recovers the rest.

Threshold sweep (0.55-0.70): mechanism arm 3.9-4.5% vs generic 18.0-25.9%; vacuous below 0.55. Paper abstract rewritten to 241 words around the gradient; 9 pages total, references from p9.
