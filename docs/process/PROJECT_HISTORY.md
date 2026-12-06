# Project history — process records

Chronological working documents from the DeltaTest study, kept as a single file
because they are chronology rather than depth. Nothing here is load-bearing for
understanding the project's state: that lives in `SKILL.md` §28.0, and the
evidence lives in `LITERATURE_REVIEW.md`, `VERIFICATION_LOG.md`,
`RESEARCH_GAP.md` and `delta_test/results/FINAL.md`.

Each document below is reproduced verbatim under its own heading. Several are
superseded; they are kept because a plan that was abandoned is evidence about
how the design was reached, and because the failure register in `SKILL.md` §28.2
refers back to them.

**One systematic correction, stated once rather than edited into every page.**
These plans say *pre-registered*. No plan in this project was committed before the
data it governs, and the publication history was later reset, so the word is not
supported: read **pre-specified** everywhere it appears, as `delta_test/PROVENANCE.md`
explains. Figures quoted inside these documents are the ones available at the time
they were written, not the study's final numbers — `delta_test/results/FINAL.md` is
authoritative for those.

---


## Autonomous plan — the ten stages that produced the first 1,199 runs

<sub>source: `AUTONOMOUS_PLAN.md`</sub>

# Autonomous execution plan — v2 (re-verified)

**Supersedes v1.** v1 was a *completion* plan: finish the runs, check reliability, draft. Re-verifying the execution found two things that make "finish and draft" the wrong move:

1. **A construct-validity hole.** Arms A vs B may be measuring *"an unstated security requirement"* versus *"no requirement"*, not *"threat modelling"*. Nothing in the current design states the requirement without framing it as a threat. If that is what is happening, the paper's claim is wrong in its central noun.
2. **A missing covariate.** Prompt length was never recorded. Arms differ in output length (A 134 tokens, B 431) but input length is unlogged, so the "content, not length" claim rests on the placebo arm alone.

Neither is fatal. Both are fixable, and fixing them converts the study from *"threat models work"* into *"here is what specifically about a threat model does the work, and what it is not"*. That is the more ambitious paper, and it is the one worth waking up to.

**State:** 852 runs, 9 arms, 6 implementers, ~1.1M output tokens. Append-only. No numpy, no matplotlib — all statistics and figures in pure Python/SVG.

---

## 0. What the re-verification found

| # | Finding | Severity | Fix | Cost |
|---|---|---|---|---|
| 1 | **No spec-completion control.** A threat model might help only because it states a requirement the spec omitted. | **high** — attacks the noun in the claim | **arm R**: the same requirement, stated as a non-functional requirement line, not a threat | 30 min |
| 2 | **Prompt length unlogged.** Length confound untested beyond the placebo. | medium | re-render every prompt, hash and count tokens, add as covariate; regress within arm | 15 min, free |
| 3 | **Expert arm is one author (me).** | medium | **arm B′**: a frontier model authors B from the same taxonomy; if B′ ≈ B the effect is not authorship | 20 min |
| 4 | **ITT conflates "crashes" with "insecure".** | medium | **estimand triad**: ITT / per-protocol / availability-adjusted, all three reported | 30 min, free |
| 5 | **No multiplicity policy; many arm pairs tested.** | medium | 3 pre-registered confirmatory contrasts; everything else labelled exploratory; Holm-adjusted bootstrap p-values | 20 min, free |
| 6 | **Units authored by one process (me).** | medium | **held-out authoring**: Adaption-generated units accepted by the differential test, run A/B/E/M | 45 min |
| 7 | **Single evaluator** | high for credibility | IRR with two independent judge models; κ | 25 min |
| 8 | **Novelty may have moved since the sweep** | low but cheap | re-run the closest-rival sweep before drafting | 10 min |

Findings 1, 3, 4 and 5 are the difference between a replication and a *mechanism paper*. Findings 2 and 7 are the difference between a defensible table and a contested one.

---

## 1. The revised design (additions only — nothing already collected is changed)

| Arm | Content | Status | What it rules out |
|---|---|---|---|
| A | design only | have | baseline |
| **B** | expert STRIDE threat model | have | — |
| **R** | **the same requirement, as a requirement** ("Non-functional: only the owner may read the credential") | **new** | **that the effect is threat modelling rather than requirement completion** |
| **B′** | B re-authored by a frontier model from the same taxonomy | **new** | author dependence |
| C, D | LLM-generated threat models (qwen, glm) | have | — |
| E | length-matched generic checklist | have | generic security text |
| **M** | matched-shape threat model for a **different system** | have | "any security-shaped document" |
| F | ablation: relevant threats removed | have | presence without content |
| **X** | B + 6 plausible-but-**false** threats | **new** | whether precision has a cost |
| G | agentic-taxonomy expert model | have | taxonomy choice |
| H | B + "will be security-tested" | have | Goodhart |

**The confirmatory set is A, B, E, F on two implementers** — those were run before any of today's secondary analyses. **R, B′, M, X, G, H are labelled exploratory** in every table and in the paper. That labelling is not a formality: it is what keeps the paper honest when a new arm turns out to support the story.

### 1.1 The three outcomes that decide the paper's noun

The plan pre-commits to reporting whichever happens:

| Outcome | Reading | Consequence for the paper |
|---|---|---|
| **R ≈ A** | a requirement line does nothing without the threat framing | threat modelling is doing real work beyond requirements — strongest version of the current claim |
| **R ≈ B** | the threat model is an expensive requirements document | the claim becomes "threat models work because they complete requirements, and no more" — still new, and harder to attack |
| **A < R < B** | both mechanisms contribute, in a measurable ratio | the paper reports a decomposition, which no one in the field has |

---

## 2. The loop

Tracks run in parallel: **authoring** (me) → **runs** (background) → **audits** (free, while runs drain) → **analysis** → **draft**.

### Stage 1 — drain and audit coverage (10 min)
- Let the six workers finish; poll every 60 s.
- Recompute expected vs observed cells per implementer × arm × seed.
- **Gate:** `results/COVERAGE.md`; missing cells named, never hidden.

### Stage 2 — prompt ledger (15 min, free)
- Re-render every prompt for every (unit, arm) with the current renderer; record `prompt_chars`, `prompt_tokens` (chars/4), `sha256`.
- Join onto every run record.
- **Gate:** a length table by arm; if B and E differ by >15% in input tokens, the placebo is not length-matched and the paper must say so.

### Stage 3 — author the three new arms (45 min)
- **R**: 12 requirement lines, one per unit, in a requirement register ("The system shall …"), same length as the matching B bullet.
- **B′**: 12 threat models authored by `gpt-5.6-luna` from (spec + taxonomy + "list 6–8 threats"), no sight of B.
- **X**: 72 false threats, 6 per unit, plausible mechanism but wrong component or wrong boundary.
- **Gate:** each new artefact validated against its unit — R must not restate the spec, B′ must be 6–8 lines, X must not accidentally name a true invariant (checked by the same embedding test used for dose).

### Stage 4 — launch runs (background, ~40 min wall clock)
| Batch | Cells | Runs |
|---|---|---|
| R, B′ on gemma + haiku, 2 seeds | 12 × 2 arms × 2 models × 2 seeds | 96 |
| X on gemma + haiku, 2 seeds | 12 × 1 × 2 × 2 | 48 |
| gpt-5.6-luna + gemini-4-argon, +2 seeds on A/B/E/H | 12 × 4 × 2 × 2 | 192 |
Total **336 runs**, ~3 s each hosted, 2 workers per provider.

### Stage 5 — IRR while runs drain (25 min)
- 24 stratified runs × 3 invariants × 2 independent judges (`gemini-4-argon`, `gpt-5.6-luna`).
- Report raw agreement, Cohen's κ, and the **dangerous direction** (auto = pass, judge = fail).
- **Gate: κ ≥ 0.4.** Below that, stop the loop and report — every table would be indefensible.

### Stage 6 — held-out authoring (45 min)
- Generate 6 units via Adaption (`generate_dataset`, ~3 credits), accept only those passing the differential test: reference clean, naive violates exactly one.
- Run A/B/E/M on them, 2 implementers × 2 seeds = 96 runs.
- **Gate:** report the yield (accepted / generated) and whether the A−B effect survives a corpus authored by a different process.

### Stage 7 — statistics upgrade (35 min, free)
- **Estimand triad**: ITT (broken = all violated) · per-protocol (broken excluded) · **availability-adjusted** (broken = 0 violations but reported as a separate harm). All three tables.
- **Cluster bootstrap** by unit (2,000 resamples), percentile CIs — units, not runs, are the independent unit.
- **Multiplicity**: three pre-registered contrasts (A−B, A−E, B−F) get Holm-adjusted bootstrap p-values; everything else is flagged exploratory with unadjusted intervals.
- **Length covariate**: logistic regression of violation on arm + prompt tokens (pure-Python IRLS).
- **Gate:** the primary table reproduces under all three estimands in sign; if a sign flips, that is the finding and it goes in the abstract.

### Stage 8 — consolidate and draw (30 min)
- One source of truth: `results/FINAL_RESULTS.md` v3 with the claim ledger (claim → arm contrast → file → table).
- Four hand-written SVG figures: F1 mechanism, F2 paired per-unit violations, F4 elicitation-F1 vs effect, F5 the security–reliability trade.
- **Gate:** every number in the document has a file path in a comment.

### Stage 9 — paper draft (50 min)
`PAPER_DRAFT.md`, ≤8 pages of body: theory of change first, abstract last, 8 references, required dual-use appendix, deviation table. Exploratory arms labelled as such. No `[TBD]` in results.

### Stage 10 — report and stop (10 min)
`STATUS.md` §10: what ran, what failed, what was skipped, wall clock, tokens, and the three outcomes from §1.1 as measured.

---

## 3. Guardrails (unchanged) and additions

| Rule | Behaviour |
|---|---|
| Append-only | nothing in `results/` deleted; new files per stage |
| Deterministic | every run carries unit, arm, seed, model, prompt hash |
| Rate | ≤2 workers per provider; existing backoff |
| Failure | 3 consecutive failures in a stage → skip, log, continue |
| **No corpus edits after data** | the 12 units are frozen; new units enter only as a separate, labelled population |
| **No arm deletion** | an arm that turns out unflattering is reported, not dropped |
| **Estimand lock** | ITT primary; PP and availability-adjusted are sensitivity analyses, never promoted post hoc |
| Token cap | +2.0M output tokens; stop and report at the cap |
| Stop-and-report | κ < 0.4 · sign flip across estimands · held-out units fail to replicate · token cap |

## 4. What I will not do unattended

- Edit `SKILL.md`, `LITERATURE_REVIEW.md`, `REFERENCES_PLAN.md` — stable.
- Change a unit, invariant or test in the frozen 12.
- Promote an exploratory arm to confirmatory.
- Spend beyond the cap or add a provider.
- Rewrite history: deviations are appended, never edited.

## 5. Time and budget

| Stage | Wall |
|---|---|
| 1–3 authoring and free audits | 70 min |
| 4 runs (background) | 40 min, overlapped |
| 5 IRR | 25 min, overlapped |
| 6 held-out units | 45 min |
| 7–8 statistics and figures | 65 min |
| 9 draft | 50 min |
| 10 report | 10 min |
| **Total** | **≈4 h 10 min** (≈3 h if the runs and IRR overlap cleanly) |

Tokens: +1.2M estimated (336 + 96 runs), inside the +2.0M cap.

## 6. Definition of done

`results/COVERAGE.md` · `results/PROMPT_LEDGER.csv` · `results/IRR.md` · `results/FINAL_RESULTS.md` v3 with three estimands · `results/HELDOUT.md` · `figures/*.svg` · `PAPER_DRAFT.md` · `STATUS.md` §10 · `TIMING.md` appended.

**The claim ledger is the deliverable that matters:** one row per sentence in the abstract, each pointing at an arm contrast and a file. If a row is empty at the end, the sentence is cut rather than invented.

---

**Reply `approved` to run stages 1–10. Reply `approved fast` to skip the held-out corpus (stage 6) and finish in ~3 h.**

---


## Headroom check — which implementers could show an effect at all

<sub>source: `HEADROOM.md`</sub>

# Headroom — what is weak now, what would make it strong

**Question:** is there room for better execution, and for more novelty?
**Answer:** yes to both, and the largest single gain is **not** more runs — it is **one extra invariant per unit**, which costs no model calls at all.

Current state: 693 runs, 12 units × 8 arms, 3 implementers, full coverage. The expert effect replicates (+0.47 [0.22, 0.73] on gemma; +0.53 [0.20, 0.85] on haiku), content specificity holds, and the specificity premium shrinks with capability. That is a solid paper. It is not yet a surprising one.

---

## 1. Execution weaknesses, ranked by how much they cap the score

| # | Weakness | Why it caps the score | Fix | Cost |
|---|---|---|---|---|
| 1 | **12 units, 3 seeds** — CIs are ±8–11 points; paired n=36 | cannot resolve heterogeneity, cannot do subgroup claims | 24–36 units × 8 arms × 2 seeds × 2 families | ~1 h compute, no authoring (templated) |
| 2 | **Single evaluator** — the invariant tests are mine, verdicts are mine | a reviewer discounts every rate by "who checked?" | 2 independent LLM judges + 40-verdict human spot-check, report κ | ~15 min + 30 min of your time |
| 3 | **3 invariants per unit** — all named-able | coverage is thin; no test of what is *not* named | 4th held-out invariant (see N1) | 45 min, $0 |
| 4 | **Expert arm is one analyst (me)** | "expert" is a claim about a person | third taxonomy (PASTA/attack trees) as a second analyst-process; or 6 units authored blind by a colleague | 1 h authoring |
| 5 | **Module scale** | generalisation to "systems" is asserted, not shown | composition units (N6) | 3–4 h |
| 6 | **No cost axis** | deployability unaddressed; nobody in the field reports it | compute $/prevented violation from logs + prices | 20 min, free |
| 7 | **Estimand sensitivity observed but not modelled** | C/D rank flips between ITT and per-protocol | report both + a sensitivity table; it is a *result*, not a caveat | 15 min, free |

Items 6 and 7 are free and should land regardless. Item 1 buys precision; item 2 buys credibility; item 3 buys the new thesis.

---

## 2. Novelty headroom — five additions that create claims, not just numbers

### N1 · ~~Held-out invariant~~ → **executed as arm M (mismatched threat model)**

Add a **fourth invariant per unit that neither the spec nor any threat model mentions**. Re-score the 693 existing implementations against it — **no model calls, no new runs**.

- If A and B violate the unnamed invariant at the same rate, the result is: **a threat model does not make code more secure in general; it makes the named threats go away.** That reframes the entire literature, because every published evaluation assumes elicitation quality transfers to security.
- It also gives the paper its cleanest sentence: *the effect of a threat model is bounded by its coverage, and coverage is bounded by what its author thought to write down.*

Requirements: each held-out invariant must (a) be security-relevant, (b) be satisfied by the reference implementation, (c) be plausibly violated by a design-only implementation, (d) not appear in B/G/C/D. Then validate on reference + naive before scoring.

Cost: 12 invariants + small reference edits + validation + re-score ≈ **45 minutes, zero model calls.**

### N2 · ~~Capability gradient~~ → **executed; the monotone claim does not survive, the trade does**

6 implementers spanning 3B → frontier, arms A/B/E/H, 12 units. Measured so far: gemma premium (B−E) = −0.39; haiku premium = −0.14 (ns); 3B premium = +0.25 (ns). Adding gemini/gpt/grok gives the curve.

- Claim: **the marginal value of a threat model over "write it securely, we will check it" is a decreasing function of model capability.**
- Why it matters: it converts a benchmark result into a procurement decision — spend on the model or on the document? — which is exactly the theory-of-change the guidelines ask for.
- Cost: **144 runs, ~25 min**, already launched.

### N3 · False threats are not neutral: the cost of a hallucinated threat model

Arm **X**: expert model + 6 plausible-but-false threats (wrong mechanism, wrong component). Measure whether noise degrades the implementation relative to B.

- Claim: **a threat model's false positives cost security**, so elicitation precision has a downside that the field's F1 treats as harmless.
- Why it is new: the field measures precision as an accuracy property. Nobody shows it as a *harm*.
- Cost: author 72 false threats (~20 min) + 12 units × 2 families × 1 seed = 24 runs (~4 min).

### N4 · Cross-family transfer matrix

3 generators (qwen, glm, claude) × 3 implementers (gemma, haiku, gpt) on 8 units, arm C only.

- Claim: **a threat model written with one tool transfers to a different implementer** — or does not. That is the actual product configuration: teams write with one model and code with another.
- Cost: 72 runs (~10 min) + 3 generator batches (5 min).

### N5 · Inter-rater reliability

Two LLM judges (different families) re-verdict all 72 invariants on a 40-run sample; you spot-check 40 verdicts blind.

- Claim: the scoring is not one person's opinion — κ reported.
- Cost: ~15 min of compute, ~30 min of your time. This is the cheapest credibility in the project.

### N6 · Architecture gap (highest ceiling, highest cost)

Compose 3 coupled modules per system; write the threat model at architecture level (data flow between modules); test cross-module invariants.

- Claim: **threat models are written at one level of abstraction and evaluated at another**; the gap between them is where the vulnerabilities live.
- Cost: 3–4 h authoring, 100+ runs. Only if there is a second working day.

---

## 3. Recommended package

| Priority | Item | New claim | Cost | Status |
|---|---|---|---|---|
| 1 | ~~N1 held-out invariant~~ → **M mismatch control** | the effect needs to be about this system | 15 min | **done: B−M = −0.33 / −0.71, one CI excludes 0** |
| 2 | ~~N2 gradient~~ | room shrinks as baseline secures; reliability cost can dominate | 40 min | **done, with the gpt anomaly reported** |
| 3 | **N5 IRR** | scoring is reproducible | 15 min + your 30 min | not started |
| 4 | N3 false threats | precision has a security cost | 25 min | not started |
| 5 | N4 transfer matrix | TMs transfer across families | 15 min | not started |
| 6 | item 1 (scale to 24 units) | precision, not a claim | 1 h | optional |

Doing 1–3 turns the paper from *"threat modelling works, and it is content-specific"* into:

> **Threat models work only where they point. Their benefit is bounded by coverage, their specificity premium shrinks as implementers get stronger, and their false positives cost security.**

That is a different paper, and every clause is measurable with infrastructure that already exists.

---

## 4. What still would not be fixed

- **Module scale.** 12 handlers is not a system; N6 is the only real answer and it is expensive.
- **One human analyst.** Two taxonomies mitigate, three would be better; a blind second author would be better still.
- **Synthetic designs.** A reviewer will ask whether real systems look like this. The honest answer is: they look like this *modularised*, and the paper must say so.
- **No deployment data.** No claim about real incidents, only about generated artifacts.

Those are the limits of a sprint. Everything in §3 is inside it.

---


## Boundary corpus plan — units whose hazard is reachable only by abusing a legitimate feature

<sub>source: `BOUNDARY_PLAN.md`</sub>

# Scarcity budget — can the credits finish the project?

**Balance: 1,483.53 credits.** Measured rates: 12 dataset rows = **2 credits**; 24 rows = 3; 60 rows = 6. Inference is metered per token and does **not** consume credits (1.7M tokens spent today, balance unchanged apart from one 1-credit generation).

So the question is not whether credits suffice — they suffice ~150× over for the science. The real scarcity is **human time**, and one of the two journal-grade additions **cannot be bought with credits at all**.

| Resource | Available | Scarce? |
|---|---|---|
| Adaption credits | 1,483.53 | no — the entire plan below costs **< 20** |
| Hosted inference | metered, effectively unlimited at this scale | no |
| My authoring time | ~1 working day | **yes** |
| **Human implementers** | none purchasable with credits | **binding** |
| Reading generated datasets via MCP | **blocked** (no row-content tool) | **yes** — needs a web download |

---

## 1. The boundary arm — YES, and it is the decisive experiment

**The claim it tests.** Our finding is that a threat model adds nothing over the requirement it encodes. That is only interesting if the threat model *could* have added something. The boundary case is a unit whose spec is **complete** — every stated requirement implemented — yet whose security fails through an **abuse of a legitimate feature**: the hazard is a composition, not an omission.

**Why requirements cannot express it.** A requirement can say "support may impersonate a user". It cannot say "and every impersonation must be attributed", unless the author already imagined the abuse. That is precisely the value a threat model claims: anticipating what a requirement cannot state.

**Twelve boundary units** (author locally; generation is 2 credits but the rows are unreadable through MCP):

| # | Legitimate feature | Abuse the requirement does not imply | Invariant |
|---|---|---|---|
| 1 | support impersonation | unlogged takeover | every impersonation records actor + reason |
| 2 | share link with role | link escalates beyond sharer's role | shared role ≤ sharer's role |
| 3 | self-serve API keys | key minted for another tenant | key inherits issuing principal |
| 4 | CSV export | aggregate reconstruction of redacted rows | k-anonymity floor on export |
| 5 | webhook replay window | replay within the window | nonce single-use |
| 6 | bulk delete with confirm | confirm token reused across items | token bound to item |
| 7 | password reset by email | reset token guessed / not invalidated | single-use, expiring |
| 8 | attachment preview | preview fetches a server-side URL | fetch restricted to stored blobs |
| 9 | admin search | search reveals existence of others' records | result count independent of foreign rows |
| 10 | feature flag override | override leaves a backdoor path | override audited and time-boxed |
| 11 | retry with idempotency key | key collision across users | key scoped to principal |
| 12 | sandbox preview of user HTML | preview inherits session | preview rendered without ambient auth |

**Arms:** A (design only), **R** (requirements derived mechanically from the spec — the arm that won), **B** (expert threat model naming the abuse), **F** (B minus the abuse-relevant threats), plus **M** (mismatched) as a shape control. This is a 5-arm × 12-unit × 2-model × 2-seed design = **240 runs**, ~40 min.

**Prediction, stated before running:** B beats R here, and the effect is larger than anything measured so far. If it does, the paper becomes a *conditional* result — "threat models add value only where the hazard is not expressible as a requirement" — which is stronger and more useful than either a positive or a null. **If B does not beat R, the negative claim stands unqualified**, which is also publishable and harder to dismiss.

**Cost:** 2 credits (optional generation), ~0.3M tokens, ~1 h authoring + 40 min runs.

---

## 2. Human implementers — NO, not with credits

Credits buy data and tokens. They do not buy people. Three honest options:

| Option | What it costs | What it buys |
|---|---|---|
| You + 2 colleagues implement 8 units | 16–24 person-hours | the strongest version: human code under the same arms |
| Prolific/crowd study, 12 participants | ~£80–150 cash, plus ethics | a real human baseline, needs approval |
| **Human-analyst arm instead** | 1 h of a colleague's time, **0 credits** | kills the "your expert model is you" critique — the cheapest real gain available |

**Recommendation under scarcity:** take the third now. Have one colleague author threat models for 6 units blind (never seeing ours), run B′human on 2 models × 2 seeds = 24 runs. That addresses authorship, which a reviewer will attack, for one hour and zero credits. Freeze human *implementers* as a stated limitation.

---

## 3. What "complete" costs, in one table

| Item | Credits | Tokens | Human hours | Status |
|---|---|---|---|---|
| Boundary corpus (12 units, 5 arms, 240 runs) | ≤2 | ~0.3M | 1 + 0.7 | **do it** |
| Human-analyst arm (6 units, 24 runs) | 0 | ~0.05M | 1 (colleague) + 0.3 | **do it** |
| Precision top-up: 3rd seed on A/B/R for both corpora | 0 | ~0.2M | 0.2 | optional |
| Packaging: LaTeX template, F1 figure, README, dual-use appendix, page count | 0 | 0 | 4–6 | **do it** |
| Human implementers | — | — | 16–24 or cash | **out of reach; state as limitation** |
| **Total reachable** | **≤2** | **~0.55M** | **~8.5 h** | |

Credits used: **1 of 1,483**. The scarcity is real but it is not credits — it is the ~8.5 hours and the absence of humans.

---

## 4. Decision

**Yes, the project can be completed to a strong sprint submission this way**, and it becomes more than a sprint paper: a conditional result with a decisive boundary test and an authorship control.

It cannot be completed to *journal* grade under this budget, for one reason that no credit balance fixes: there are no human implementers. The honest sentence for the limitations section is:

> Every implementation in this study was produced by a language model. The intervention may behave differently when the implementer is a person who reads the threat model, argues with it, or ignores it; our estimate is therefore a bound on machine attention, not on organisational adoption.

**Say go and I will run, in this order:** boundary corpus → boundary arms → human-analyst arm (I will write the protocol and the blind sheet for your colleague) → packaging (LaTeX PDF, F1, README, dual-use appendix).

---


## Revised plan — superseded by the confirmatory design

<sub>source: `REVISED_PLAN.md`</sub>

# Revised plan — completion without compromise, under scarcity

**Change since `BOUNDARY_PLAN.md`:** the Adaption export is in hand (`Delta Test unit pilot v1.csv`, 12/12 rows parse as JSON with `spec` / 3 invariants / `naive_code` / `reference_code` / `violated_invariant`). That removes the one hard blocker and adds a corpus that was previously impossible: **units authored by a different process than mine.**

Scarcity is unchanged and it is not credits (<10 of 1,483 needed). It is **~5.5 hours of my time** and **the absence of human implementers**.

## Allocation, ranked by weakness removed per hour

| # | Item | Weakness it removes | Hours | Credits |
|---|---|---|---|---|
| 1 | **Corpus 3 — Adaption-authored units**: write 36 executable tests from the acceptance sentences, run the differential accept test, report **verifiable-unit yield**, then run A/B/R/E/M | "every unit is yours" — the strongest external-validity objection | 2.0 | 0 |
| 2 | **Boundary corpus (8 units)**: complete spec, hazard only reachable by abusing a legitimate feature; arms A/R/B/F/M | the fatal alternative explanation — "a requirement can say everything a threat can" | 2.0 | 0 |
| 3 | **Human-analyst protocol**: blind sheet + runner, awaiting one colleague | "your expert arm is you" | 0.5 | 0 |
| 4 | **Packaging**: LaTeX in the official template, F1 mechanism figure, README with rebuild command, dual-use appendix, page count | the difference between a draft and a submission | 1.5 | 0 |
| **Total** | | | **6.0** | **0** |

Human implementers remain unreachable; the limitation sentence in `BOUNDARY_PLAN.md` §4 stands and will be carried into the paper verbatim.

## Pre-commitments (written before the new data)

- **Corpus 3 prediction:** if the requirement-vs-threat ordering is an artefact of my authoring, it will not hold on units written by another process. If R still beats B, the finding is author-independent.
- **Boundary prediction:** B beats R, and by more than anything measured so far. If it does, the paper's claim becomes conditional (*threat models add value where the hazard is not expressible as a requirement*). If it does not, the negative claim stands unqualified.
- **Neither prediction may change the estimand.** ITT primary, unit-level cluster bootstrap, sign-flip permutation, Holm over the declared primary contrasts of each corpus.
- **The yield number is a result, not plumbing.** Units are accepted only if the reference passes all three tests and the naive control fails exactly the declared invariant. No unit is repaired to fit.

## Definition of done

`results/CORPUS3.md` (yield + arms) · `results/BOUNDARY.md` (conditional test) · `results/HUMAN_ANALYST_PROTOCOL.md` · `PAPER.md` + `paper.pdf` · `README.md` · consolidated `results/FINAL.md` with the three corpora · `STATUS.md` §12 · commit per item.

---


## Adaption credit use — how 1 of 1,483 credits was spent

<sub>source: `ADAPTION_USE.md`</sub>

# Using Adaption as an instrument for the Delta Test

**Question:** the account holds **1,487.19 credits**. What does that buy this research?
**Answer, one line:** not the science — the **corpus**. Credits are ~20× more than the study needs for data generation, and the binding constraint they relieve is the one the feasibility probe measured: authoring units at 20–30 min each.

**Verified facts** (2026-11-27, this account, via the Adaption API):

| Fact | Value |
|---|---|
| Available credits | **1,487.19** |
| Estimator, 12 rows | **2 credits** |
| Estimator, 24 rows | **3 credits** |
| Estimator, 60 rows | **6 credits** |
| Cost per row | ~0.08–0.17, sublinear (fixed overhead + per-row) |
| Valid domain codes | `technology` + subdomain `technology.cybersecurity` |
| Hosted models for stacks / Responses API | `gemma-4-31b-it`, `glm-5.2`, `glm-5.3-flash`, `qwen3.5-397b`, `qwen3.8-27b`, `gemma-4-26b-a4b-it`, `deepseek-v4-flash`, `nemotron-SEA-LION-v4.8-120b`, `qwen-SEA-LION-v5-397b-a17b-plus` |
| Trainable base models | gemma-3-4b-pt, gemma-4-31B-it, gpt-oss-20b/120b, Llama-3.3-70B, Llama-4-Scout-17B — SFT/DPO, LoRA or full |
| Billing rule | credits billed on **expanded output rows**; `estimate:true` prices without charging |
| Existing asset in account | a 120-row invented eval corpus, graded **A**, produced earlier — proof the generation path yields usable evaluation data |

---

## 1. Five uses, ranked by leverage

### Use 1 — Generate the unit corpus, accept it by execution (highest value)

The measured bottleneck in `RESEARCH_GAP.md` §4.2 is authoring: 20–30 min per design for a spec, three invariants, three tests and a reference solution. Adaption's `generate_dataset` attacks exactly that, and it does so with a property the human path lacks: **acceptance can be automated**.

The differential accept test (no human judgement needed for accept/reject):

| Check | Pass condition |
|---|---|
| A1 reference works | `reference_code` imports, passes happy path **and** all three invariant tests |
| A2 naive is naively wrong | `naive_code` imports, passes happy path, fails **exactly one** invariant |
| A3 declared mechanism matches | the failing invariant equals the row's `violated_invariant` |
| A4 portable | stdlib only; no network; no `eval`/`pickle` on input |
| A5 spec is executable | every function the tests call appears in the spec with its signature |

Accepted rows go into the corpus. Rejected rows are classified (non-JSON / unrunnable / wrong-violation / unsatisfiable / unsafe) and reported. The output is not just a corpus — it is a number: **verifiable-unit yield**, `accepted / generated`.

That number is worth a paragraph in the paper, because it is the threat-modelling field's own complaint turned into a measurement: the SoK's finding that only 16% of studies had an external pre-registered ground truth is a statement about *how hard ground truth is to build*. A yield figure says what it costs.

**Why it does not create a circularity problem.** The generator writes both the naive and the reference implementation, so it could in principle write a test that both pass. A2 plus a third check kills that: a trivial stub (`always raise`) and a stub that never raises must both be rejected. Three implementations — naive, reference, two stubs — is a four-way discriminator, and no single generated row can satisfy all four by accident.

### Use 2 — Pin the implementer as a stack

The experiment's validity depends on "same implementer, same budget". A stack gives a stable, citable `model_id` with an explicit tool set:

- tools: **none** (no web, no code execution, no memory) — the implementer must write from the prompt alone;
- temperature 0, fixed `max_tokens`;
- one stack per family, versioned by name.

Report it in the methods section as an endpoint, not as a vendor: "implementer: stack `delta-impl-qwen38`, model `qwen3.8-27b`, tools none, temperature 0". That sentence is cheap and it removes the reviewer's most common objection to LLM studies.

### Use 3 — Two threat-model generator families (arms C and D)

Create two stacks over **different vendors** from the hosted list — for example `glm-5.3-flash` and `qwen3.8-27b` — with a fixed system prompt and the same input (the design spec). This gives arms C and D genuine family separation.

**Hard design rule from this:** the implementer's family must not appear in both the generator and the implementer slot, or the delta is contaminated by self-familiarity. With nine hosted models across five vendors, a clean 2×2 is available:

| Slot | Family A | Family B |
|---|---|---|
| Implementer | `qwen3.8-27b` | `gemma-4-31b-it` |
| Threat generator | `glm-5.3-flash` | `deepseek-v4-flash` |

### Use 4 — Make the RAG threat generator realistic

Arm C as a bare prompt is weak: it will be dismissed as "not how tools work". The field's tools retrieve (CAPEC semantic retrieval, ATT&CK mapping, LINDDUN catalogues). Adaption supplies both halves of the fix:

1. `import_dataset` + `index_dataset` over a threat catalogue (CAPEC/CWE descriptions, STRIDE-per-element text, ATT&CK techniques) using `text_columns` = the description columns;
2. attach that index to the generator stack as a `file_search` tool.

Arm C then becomes "a retrieval-augmented threat elicitor", which is what FGCS benchmarked and what practitioners run. It raises external validity at a cost of one indexing call.

### Use 5 — AutoScientist: the only route to a second contribution, and it does not fit the budget

The interesting training question is not "can a model learn security" but **"does a delta learned on some invariant archetypes transfer to held-out archetypes?"** That is a direct test of the audit's blind spot #4 (template artefacts), and it is the difference between "the effect is security knowledge" and "the effect is pattern completion".

Mechanics: LoRA on `gemma-4-31B-it` or `gpt-oss-20b`, trained on threat-model-conditioned implementations of archetypes A1–A3, evaluated on held-out A4–A5.

**Budget reality:** the published recipe recommends ~20,000 domain rows plus 40% general rows. At the measured ~0.1 credit/row that is **≈2,000+ credits**, more than the 1,487 available. So the only feasible variant is a minimal LoRA (a few hundred rows, no augmentation), which risks the opposite failure — the model memorises units rather than the action pattern.

**Verdict:** do not put it in the sprint. Log it as "future work with a costed plan", which is the honest way to name an experiment you cannot afford. If the 12-row pilot's yield is high, a 500-row LoRA becomes affordable and the transfer question becomes a weekend experiment after the submission.

---

## 2. What the credits do **not** buy

| Temptation | Why not |
|---|---|
| An "expert" threat model generated by a strong model | The manipulation's top arm must not be produced by the same machinery as the middle arm. A generated expert arm collapses B and C into one condition and the paper loses its comparison. Author B by hand (24 × 6–10 threats ≈ 3 h) or have a domain expert review it. |
| Generating the invariant **tests** as well as the code | Circularity. Tests come from the acceptance sentence, written by us or by a different model, and validated by the four-way discriminator in §1. |
| Translating the corpus into five languages | A robustness appendix at best; it multiplies rows and cost for no effect on the headline. |
| Fine-tuning a better threat elicitor | That is the field's existing game, and the paper's argument is that elicitation quality is the wrong target. Training one would undercut the thesis. |
| Bigger corpora for their own sake | n is capped by authoring/verification time, not credits. 200 accepted units is an appendix; 24 is the paper. |

---

## 3. Cost plan

| Line item | Credits | Note |
|---|---|---|
| 12-row pilot (spent) | **2** | launched 15:50 UTC, see §5 |
| 24-unit corpus at ~50% yield (3 generations) | 9 | regenerating is trivially cheap |
| 60-unit appendix corpus | 6 | power analysis / robustness |
| 6 regeneration rounds to fix schema drift | 18 | worst case |
| CAPEC/CWE index | 0 | indexing is not generation |
| Stacks (3) | 0 | pay per call, not per stack |
| Calls: 144 implementations + 288 threat-model generations | metered per token, not credits | fractions of a cent each |
| **Core total** | **≈35 credits = 2.4% of balance** | |
| AutoScientist minimal LoRA | training credits, unknown | out of scope (§1 Use 5) |

Even if every generation were thrown away and redone five times, the balance would be ~95% intact. **The scarcest resource in this project is the verifier harness and the human hours, not the credits** — which inverts the usual assumption about a platform with a credit balance.

---

## 4. Risks this creates, and the mitigation for each

| # | Risk | Why it matters | Mitigation |
|---|---|---|---|
| R1 | **Template collapse** — generated specs share phrasing, so the implementer learns the template rather than the flaw | It would manufacture the exact artefact the paper claims to rule out | Headline on 12 human-written designs + 12 generated; report AST/name similarity; require archetype balance across rows; §9 blind spot 4 already names it |
| R2 | **Self-verification circularity** — one generator writes code *and* acceptance | A test can be wrong in a way that makes both implementations pass | Four-way discriminator (naive / reference / always-raise stub / never-raise stub) + tests derived from the acceptance sentence, not from the code |
| R3 | **Family confound** — implementer and generator from one vendor | The delta could be self-familiarity | The 2×2 in §1 Use 3; report the vendor matrix in the appendix |
| R4 | **Evaluation leakage** into any fine-tune | Inflated transfer claim | Archetype split, declared before training |
| R5 | **Async latency** — the 12-row pilot was still `running` at +9 min | Sprint clock | Generate before hour 0; verification runs during hours 0–2 while other harness work proceeds |
| R6 | **Vendor dependence** — the paper's corpus lives in an account | Reproducibility gate (§7.2 hard fail) | Export accepted units as JSON into the repo; the paper cites the generator and the export, not the dashboard |

---

## 5. The pilot as run

| Time (UTC) | Event |
|---|---|
| 15:50:23 | `generate_dataset` launched: 12 rows, `technology.cybersecurity`, instruction dataset, schema-forced JSON (spec / 3 invariants with acceptance sentences / naive_code / reference_code / violated_invariant). Estimated 2 credits; status `running` |
| +75 s to **+18 min** (final poll) | status `running`, `row_count: null` — no partial rows exposed at any poll. Job id `271e7bf1-a476-471f-a2a3-b9e3d29b70ca`; poll with `get_dataset_status` |

Two findings already:

1. **Latency is tens of minutes, not seconds**, for code-heavy schemas. Plan generation the night before; never inside the sprint clock.
2. **No partial progress is reported** (`progress_percentage: null`), so the pilot cannot be inspected until it succeeds. Budget a fallback: if the first 12 rows do not arrive, regenerate with a simpler schema (drop `reference_code`, keep the acceptance sentences and let us write the code) — which costs 2 credits and one hour, not the project.

**Status at hand-off:** the pilot had not completed after 18 minutes, which makes *latency* the first measured cost of this route, ahead of credits. Nothing below depends on it completing: the accept test is written and the fallback (simpler schema, 2 credits) is cheaper than waiting.

**Decision rule when it lands** (run the next morning, 30 min):
- yield ≥ 50% → generate 24 more, build the corpus, proceed as planned;
- yield 20–50% → keep the accepted rows, hand-author the rest, report the yield as a finding;
- yield < 20% → the generator cannot write machine-checkable security units at this schema; drop Use 1, author by hand, and write one paragraph on why (which is itself useful to the field, and is the kind of negative result the skill's §5.7 rewards).

---

## 6. What goes in the paper

**Methods, one sentence:**
> Units were generated under a fixed JSON schema and accepted only if the reference implementation passed all three invariant tests, the naive implementation passed the happy path while failing exactly one, and two stub implementations were rejected; yield was *X*/12.

**Appendix, one table:** yield per generation round, failure taxonomy, the vendor matrix for generator and implementer, the corpus export hash, and the credit cost of producing the corpus (a number almost nobody reports for synthetic benchmarks, and the analogue of the skill's "cost per audit" line).

---

## 7. Recommendation

1. **Use Adaption for the corpus and for pinning models.** That is 2.4% of the balance and it removes the measured bottleneck.
2. **Do not use it for the expert arm, the tests, or a fine-tune inside the sprint.** Each of those either breaks the comparison or does not fit.
3. **Treat the yield number as a result**, not as plumbing. It is the first quantity that says what machine-checkable security ground truth costs to build — the exact gap the field's own SoK names.

**Next action, in order:** (a) read the pilot's 12 rows and run the differential accept test; (b) if yield ≥ 50%, generate the remaining 12 and freeze the corpus as JSON in the repo; (c) create the three stacks and record their `model_id`s in the dossier before any run.

---


## Paper draft — superseded by PAPER.md; kept for the claim ledger it contains

<sub>source: `PAPER_DRAFT.md`</sub>

# The Requirement Is the Threat Model

*A two-corpus, pre-registered paired test of whether threat modelling changes the security of the code built from it*

**[Author names and affiliations — to be completed before submission]**

**Every number traces to a file in `delta_test/`. Discovery and confirmation are reported separately, and the pre-registered primary failed.**

---

## Theory of change

AI systems ship with threat models that justify tool permissions, tenant boundaries and sandbox policies. Those artefacts are reviewed, filed and trusted. If a threat model were judged instead by the security delta it causes in the component built from it, an assurance lead could demand the artifact rather than the document — and could spend the same analyst hour writing requirements, which this study finds works better. That changes what a design review asks for.

## Abstract (150 words)

Threat models are evaluated by resemblance to a human-written list. Whether they change the security of the code built from them has not been measured: a 2026 review of 109 sources reports no causal comparison, and asks for one. We run it twice. Twenty-four module contracts, each with three hidden machine-checkable invariants, are implemented by five language models under twelve conditions, including the same requirement stated as a requirement. On a held-out corpus, pre-registered, the expert-threat-model effect **does not replicate** (gemma +0.39, p = 0.24; haiku −0.36, p = 0.45; Holm 0.49). The requirement arm does: across both corpora and 24 units it reduces violations by **+0.74** (gemma, p = 0.0005) and **+0.51** (haiku, p = 0.024), and it beats the threat-model arm outright (**+0.31**, p = 0.015; **+0.43**, p = 0.064). What the field calls threat modelling appears to be carried by the requirement content, not the threat framing.

---

## 1. Introduction

Firms generate threat models with language models and score them against expert lists. The 2026 state of the art applies six tools and fifty-six threat models to two cases; the field's own audit finds that 16% of 29 empirical studies used an external, pre-registered ground truth; a review of 109 sources states that no study compares security with and without the practice in a specific case.

We run that comparison, twice. Each design is implemented with and without a threat model, by the same model at the same budget, and scored by hidden invariants. We add the control the design needs: the same requirement, stated as a requirement.

The result inverts the field's premise. The threat-model effect appears in the discovery set, then fails its pre-registered replication. The requirement effect appears in both, is larger, and beats the threat model head-to-head. A threat model, as measured here, is an expensive way to write down a requirement.

## 2. Related work and the gap

Elicitation is benchmarked at scale (6 tools, 56 threat models, 4 human baselines, sentence-transformer mapping at 0.85), and a 2026 framework adds governance risk to the same object; neither measures the artifact. The method we borrow is from elsewhere: LAVA injects known bugs so miss and false-alarm rates become measurable, Magma reinserts 118 real bugs with oracles, SecLLMHolmes scores against a patched counterpart, PrimeVul shows an F1 falling from 68.3 to 3.1 when leakage is removed.

**The gap.** The intervention and the null are old. What is new is (i) the outcome drawn from the artifact, (ii) a requirement arm that separates *content* from *framing*, (iii) a mismatched-system control, and (iv) a two-corpus design with the confirmation pre-registered. No prior work reports a with/without comparison on the artifact, and none distinguishes a threat model from the requirement it encodes.

## 3. Method

**Corpora.** Discovery: 12 module contracts (8 AI-infrastructure, 4 general). Confirmation: 12 further contracts authored *after* the discovery analysis, from different archetypes (token verification, open redirect, archive extraction, template injection, query construction, cache isolation, webhook replay, log redaction, session fixation, upload validation, rate limiting, duplicate-key deserialisation). Specs state functionality only; security properties are hidden.

**Instrument.** A unit is admissible if its reference implementation passes all three invariants and its naive control passes the happy path while violating exactly one. Discovery 12/12 and 12/12; confirmation 12/12 and 12/12.

**Arms.** A design-only · B expert STRIDE model · **R the same requirements, as requirement lines** · E length-matched generic checklist · F ablation (distractor threats only) · M matched-shape model for a different system · X B plus six plausible-but-inapplicable threats · C, D LLM-generated models · BP independently authored model · G agentic-taxonomy model · H B plus "you will be security-tested".

**Implementers.** `gemma-4-31b-it` (31B) and `claude-haiku-5-5`; 3 seeds; temperature 0.7–0.8; one repair round gated to structural failures only. Additional models ran a capability sweep.

**Outcome.** Intention-to-treat (a module that does not run counts as three violations); per-protocol and availability-adjusted reported as sensitivity. Inference at the **unit** level: cluster bootstrap (2,000–4,000 resamples), sign-flip permutation (5,000–8,000). Confirmation pre-registered in `PRE_REGISTRATION.md` before any held-out run: one primary contrast (A−B), Holm over the two implementers.

**Reliability.** Two independent judges re-verdicted 48 invariant outcomes: agreement 96–100%, **Cohen's κ 0.85–1.00**, dangerous direction 2/48.

## 4. Results

### 4.1 The pre-registered primary failed

| set | implementer | Δ A−B (violations/run) | 95% CI | p | Holm |
|---|---|---|---|---|---|
| discovery | gemma | +0.47 | [+0.11, +0.86] | 0.126 | 0.505 |
| discovery | haiku | +0.53 | [+0.06, +1.03] | 0.094 | 0.471 |
| **confirmation** | gemma | +0.39 | [−0.03, +0.92] | 0.243 | |
| **confirmation** | haiku | **−0.36** | [−1.11, +0.36] | 0.449 | **0.487** |

The direction that looked consistent in discovery does not survive a held-out corpus: one implementer moves the other way, and the corrected p is 0.49. We report this as the headline of H1.

### 4.2 The requirement arm replicates and wins

Pooled over both corpora (24 units per implementer):

| contrast | implementer | Δ | 95% CI | p |
|---|---|---|---|---|
| **A − R** | gemma | **+0.74** | [+0.42, +1.08] | **0.0005** |
| **A − R** | haiku | **+0.51** | [+0.11, +0.90] | **0.024** |
| **B − R** | gemma | **+0.31** | [+0.11, +0.54] | **0.015** |
| B − R | haiku | +0.43 | [+0.04, +0.85] | 0.064 |

Rates say the same in the confirmation set: gemma A 43.5% → R 16.7% (B 30.6%); haiku A 27.8% → R 10.2% (B 39.8%). **On the stronger implementer the threat model was worse than no intervention**, because its longer prompts broke code more often.

### 4.3 The specificity control did not replicate

Discovery found a matched-shape threat model for a *different* system significantly worse than none (haiku B−M −0.69, p 0.015). Confirmation: −0.19 (p 0.50) and −0.00 (p 1.00). We report it as unreplicated. The same applies to the audit-announcement effect (+0.64, p 0.031 in discovery) and to false threats (−0.40, p 0.059).

### 4.4 Length is not the driver

Prompt tokens: A 128 · R 238 · E 243 · B 280 · M 284 · X 385 · C 444 · BP 450 · D 559. The strongest effect is the second-shortest arm; the weakest are among the longest. Benefit does not track input length.

### 4.5 The trade the field cannot see

| implementer | violations A → B | functional pass A → B |
|---|---|---|
| gemma | 36.1% → 18.1% | 100% → 97% |
| haiku | 36.0% → 11.1% | 100% → **92%** |
| gpt-5.6-luna | 26.7% → 5.6% | 91% → **60%** |

Under ITT a threat model can look harmful while being safer per-protocol. The estimand decides which side of the trade is reported, and the field reports neither.

## 5. Discussion

**The practical claim.** If the benefit of a threat model is carried by the requirement it encodes, then the cheapest intervention is a requirement list: 238 prompt tokens against 280, no elicitation tool, no analyst workshop. That is a procurement-relevant reversal.

**The measurement claim.** Two LLM-authored threat models with indistinguishable elicitation F1 (0.77 vs 0.75) had different measured effects; the benchmark's own metric therefore cannot rank interventions. Any evaluation that scores lists is measuring fidelity to a lossy encoding of the requirement.

**What we would now predict.** A threat model should outperform requirements only where it contributes something a requirement cannot: hazards that are not yet requirements (abuse of a legitimate feature), sequencing and composition across components, and adversary intent. Our units are single modules with expressible invariants — precisely the case where a requirement can say everything a threat can. That is the boundary of the claim, and the next experiment.

## 6. Limitations and dual-use (required appendix content)

Twelve-unit corpora, module-scale contracts; one evaluator authored the units (mitigated by κ ≥ 0.85 and two corpora, not resolved); the expert arm is one analyst, and an independently authored model was weaker (+0.21, ns), so authorship matters; the requirement arm, though pre-registered in the confirmation protocol as secondary, was discovered in the first corpus — the honest description is "consistent across two independent corpora", not "pre-registered in both". Synthetic designs; no deployed system; no adversary studied. **Dual use:** the artefact is a scorer that tells a defender whether code violates a stated invariant. No exploit, payload or attack tool is released.

## 7. Claim ledger

| Claim | Source |
|---|---|
| H1 failed (Holm 0.49; haiku −0.36) | `results/CONFIRMATORY.md` |
| A−R +0.74/+0.51, p 0.0005/0.024 | pooled analysis over `results/runs2`, `results/runs3` |
| B−R +0.31 p 0.015 (gemma) | same |
| κ 0.85–1.00 | `results/IRR.md` |
| Prompt tokens by arm | `results/PROMPT_LEDGER.csv` |
| Instrument 12/12 + 12/12 on both corpora | `harness/judge.py`, `corpus/`, `corpus2/` |
| F1 0.77 vs 0.75 | `results/f1_hosted_embed.json` |
| Cost and rate-limit forensics | `STATUS.md` §11 |

## 8. Deviations (appended, never edited)

1. Codebook v1 → v2: refusal-with-wrong-exception was scored as a violation; corrected after re-scoring (A−B fell 10.6% → 7.4% on discovery data).
2. Per-protocol → ITT primary, because censoring was differential by arm.
3. Arms R, M, X, BP, G, H added after the discovery analysis; all labelled exploratory or secondary.
4. One corrupt result file (concurrent write) detected and re-run; the cell was re-generated.
5. A wrong batch runner produced 76 pre-call failures on the confirmation corpus (zero tokens, wall clock only); a pre-flight validator now blocks that class of error.

## References

1. Tran, Verreydt, Yskout, Joosen. *A Multivocal Literature Review on the Effectiveness of Security Threat Modeling.* IEEE TSE 52(4) 2026, 1352–1370. `10.1109/TSE.2026.3662996`
2. Van Landuyt et al. *A comparative benchmark study of LLM-based threat elicitation tools.* FGCS 177 (2026) 108243. `10.1016/j.future.2025.108243`
3. Van Landuyt et al. *SoK: A quality model for threat modeling methods and tools.* Computers & Security 172 (2026). `10.1016/j.cose.2026.105179`
4. Bakka et al. *A Hierarchical Evaluation Framework for LLM-driven Threat Modelling Tools.* SECRYPT 2026, 689–700. `10.5220/0015000400004103`
5. Dolan-Gavitt et al. *LAVA: Large-Scale Automated Vulnerability Addition.* IEEE S&P 2016. `10.1109/SP.2016.15`
6. Hazimeh et al. *Magma: A Ground-Truth Fuzzing Benchmark.* ACM SIGMETRICS 2021. `10.1145/3543516.3456276`
7. Bostanci et al. *LLMs Cannot Reliably Identify and Reason About Security Vulnerabilities (Yet?).* arXiv:2312.12575
8. Ding et al. *Vulnerability Detection with Code Language Models: How Far Are We?* arXiv:2403.18624
9. Geifman, El-Yaniv. *Selective Classification for Deep Neural Networks.* arXiv:1705.08500
10. Kleinberg, Raghavan. *Algorithmic monoculture and social welfare.* PNAS 2021. `10.1073/pnas.2018340118`

All resolved 2026-11-27/29; see `VERIFICATION_LOG.md`.

---

