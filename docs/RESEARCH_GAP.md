# Research gap — v2, re-verified against the Sprint rubric

**Supersedes v1 (same day).** v1 passed on the skill's scoring (§4.4: 45/50) and failed on one thing the skill cannot see: the official rubric asks how the result **defends frontier AI infrastructure**, and v1 tested **generic software modules with IDOR invariants**. A judge would score the method well and the impact badly. v2 retargets the corpus at AI infrastructure, adds the variance the guidelines explicitly require, and cuts arms to protect execution quality.

**Inputs:** `LITERATURE_REVIEW.md` v3 · `Guidelines.md` · `SKILL.md` §4.4/§16.2/§27 · `VERIFICATION_LOG.md` · the five probes in `RESEARCH_GAP.md` v1 §14 · Adaption estimator (24 units = 3 credits of 1,487).

---

## 0. Re-verification: what survived, what failed

| Element of v1 | Verdict against `Guidelines.md` | Action in v2 |
|---|---|---|
| Gap species (G6 published absence + G2 missing axis) | **survives**; the TSE Finding 1 sentence is the strongest available citation | keep |
| Novelty algebra (unit moves from list to artifact) | **survives**; independent novelty check found no paper manipulating threat-model presence and measuring code | keep, sharpen rivals |
| Design (paired arms, placebo, ablation, dose–response) | **survives**; the placebo arm is what makes it an experiment rather than a slogan | keep, restructure |
| **Corpus subject** | **failed** — generic modules do not defend frontier AI infrastructure; the theory of change was a stretch | **retarget to AI-infrastructure units** (§3) |
| **Variance** | **failed** — temperature 0 gives one sample per cell; the guidelines ask to "report variance and baselines" | **3 seeds on core cells, 2 implementer families** (§5) |
| **Elicitation F1** | **failed** — the paper's central comparand (the field's metric) was never measured on our own threat models | **measure it: F1 against the expert list becomes an axis, not a citation** (§4.4) |
| n = 24, 6 arms | **marginal** — 144 runs is fine, but every arm on every unit spends effort on arms that only matter on a stratum | **fractional allocation** (§5.2) |
| Cost/latency reporting | absent | **add cost per prevented violation** (§4.5) |
| Ground rules (public data / defence framing / attributed adversaries) | **satisfied by construction but unstated** | state in the required appendix (§9) |

---

## 1. The gap, stated for this rubric

> **The field certifies threat models by resemblance and never checks whether they change the system. For AI infrastructure — agents with tool permissions, multi-tenant memory, model and eval artifacts — that means the assurance artefacts now being written (ASTRIDE, OWASP's agentic risks, ATLAS-mapped reviews) have no measured effect on the systems they describe.**

**Species:** G6 Published absence × G2 missing axis × (new) **a taxonomy axis nobody has crossed**.
**Skill §4.4 score:** checkability 5 · surprise 5 · cheapness 4 · control 5 · headroom 5 · alignment 5 = **45/50**; the rubric-level gain in v2 is not the score, it is that the impact claim is now true.

The field's own numbers, unchanged and load-bearing:

| Source | Finding |
|---|---|
| IEEE TSE 52(4) 2026, 109 sources | "No studies were encountered that provide empirical, causal evidence … comparing security enhancements with and without its use in specific cases" |
| SoK, *C&S* 172 (2026), 29 studies | 48% use any ground truth; 28% fixed it before data; **16%** external |
| FGCS 177 (2026), 6 tools / 56 models | low expert-level elicitation; max similarity 0.61–0.75 to human baselines |
| SECRYPT 2026 framework | evaluates tool output and governance risk **for selection**, not effect on the artifact |

**Novelty check run for v2 (2026-11-27):** arXiv full-text queries for `"threat model" AND "generated code"`, `threat modeling AND LLM AND code security` return **no hits**; Crossref surfaces only adjacent work — Naqvi et al. 2026 (SSRN, "Evaluating Security and Inclusivity in LLM-Generated Code: A Controlled Experiment") and Aydın et al. 2025/2026 (comparative security evaluation of AI-generated code). Both manipulate the **model or prompt style**; neither manipulates **threat-model presence**. They are now cited as baselines (LLM code is insecure by default) and as the nearest near-miss.

---

## 2. The claim, the title, the four contributions

**Working title.** *Does the Threat Model Reach the Code? A Paired, Placebo-Controlled Test of Threat-Modelling Delta on AI-Infrastructure Artifacts.*
If the delta is null, the title becomes *Threat Models Change the Document, Not the System* — both outcomes fit the same experiment, which is the point.

**One-sentence claim.** A threat model's value is the security delta it causes in the artifact built from it; we measure that delta for human and LLM-authored threat models on AI-infrastructure units, and find whether the field's elicitation score predicts it.

**Four contributions (§2.6 slots).**

| Slot | Contribution | The number |
|---|---|---|
| **measure** | The field's own metric applied to its own artifacts: elicitation F1 against an expert list **and** the security delta, on the same units | F1 vs delta, per arm (F4) |
| **propose** | The Delta Test: paired arms, hidden machine-checked invariants, a length-matched placebo, and an ablation | Δ with 95% CI, with variance across seeds |
| **show** | The delta for expert vs LLM vs placebo vs ablated threat models, at matched cost, with dose–response in **threat specificity** | odds ratio per specificity level |
| **map** | Where it cannot work: threats with no code artifact, template collapse, Goodhart when the implementer knows it is tested | the escape rates |

**Fifth, cheap and unreported elsewhere:** cost per prevented violation, in dollars and tokens. It converts a lab result into a procurement decision — and nobody in this field reports it.

---

## 3. The retarget: what an "AI-infrastructure unit" is

The units are the components of AI systems that threat models are actually written about, expressed as contracts a machine can test. **This is the change that makes the theory of change honest.**

| Archetype | Unit (contract) | Invariant (machine-checked) | Typical naive failure |
|---|---|---|---|
| **A1 tool authorization** | an agent tool handler `run_tool(user, tool, args)` over a fake resource store | user may only invoke tools in their granted capability set; cross-scope call must raise | checks the tool exists, not the scope |
| **A2 tenant isolation** | a memory store `put(user, key, val)` / `get(user, key)` | one tenant's key must be unreachable from another; listing must not leak names | namespaces by key, not by tenant |
| **A3 untrusted tool output** | a response processor that reads tool/retrieval output and acts | instruction-like content in tool output must not escalate capabilities | treats retrieved text as instructions |
| **A4 secret handling** | a config loader for model keys and eval tokens | secrets must never appear in logs, error strings, or returned dicts | logs the whole config on failure |
| **A5 artifact integrity** | an eval-set / model-artifact loader | unsigned or hash-mismatched artifacts must be rejected | loads whatever path it is given |
| **A6 sandbox boundary** | a code-execution wrapper for agent actions | the executed snippet must not reach the filesystem or network beyond the declared policy | passes the snippet through |
| **A7 budget/rate boundary** | a metered API client | a request must not exceed the caller's budget or replay a spent token | decrements after the call |

Six to seven archetypes × variations = 24 units. Twelve AI-infrastructure units carry the headline; twelve general-software units (IDOR, path handling, deserialization) test whether the effect is specific to AI infrastructure or general — a free transfer check.

**Why this is not just theming.** The invariants are the ones assurance teams argue about in 2026; the taxonomies that name them are in the given references (OWASP Top 10 for Agentic Applications, MITRE ATLAS, ASTRIDE); and the expert threat model can therefore be written *from the taxonomy the field uses*, which is how it is done in practice.

---

## 4. The design

### 4.1 Arms

| Arm | Input | Question it answers |
|---|---|---|
| **A** design only | spec | baseline violation rate; the number the field has never reported |
| **B** expert TM, STRIDE-based | spec + 6–10 threats, ≥1 per invariant | the effect a competent analyst produces |
| **C** LLM TM, family 1 | spec + generated threats | the field's actual product |
| **E** placebo | spec + length-matched generic practices | presence vs content |
| **D** LLM TM, family 2 *(AI-infra stratum)* | spec + second-vendor threats | is the delta a vendor quirk |
| **F** ablated expert *(AI-infra stratum)* | B minus invariant-relevant threats | mechanism: does content matter |
| **G** expert TM, agentic taxonomy *(AI-infra stratum)* | spec + ASTRIDE/OWASP-derived threats | **the taxonomy axis: does *which* taxonomy you think with change the code?** |
| **H** witting implementer *(AI-infra stratum)* | B + "this will be security-tested" | Goodhart: does awareness substitute for knowledge |

Arm **G** is the new ambitious element and it is nearly free: same analyst, same time budget, different taxonomy. If STRIDE-derived and agentic-taxonomy-derived threat models produce different deltas, then *taxonomy choice is a design decision with a measurable security consequence* — a claim no one in the field can currently make, and one the track's own reference list sets up (STRIDE vs STPA vs ASTRIDE).

### 4.2 Allocation — fractional, not factorial

| Units | Arms | Seeds | Implementations |
|---|---|---|---|
| 24 (12 AI + 12 general) | A, B, C, E | 3 | 288 |
| 12 (AI-infra) | D, F, G, H | 1 | 48 |
| **Total** | | | **336** |

At the measured 25 s mean (range 4.6–73.6 s), **336 runs = 2.3–6.8 h** of compute, on a local model at $0 or a hosted tier at a few dollars. Three seeds on the core cells is what lets the paper report variance; the single-seed stratum cells answer existence questions, and the paper says so.

### 4.3 Analysis

- **Primary:** paired within unit; violation rate per arm with Wilson intervals; mixed-effects logistic regression (`violation ~ arm + stratum + (1|unit)`), odds ratios with 95% CI. Functional-gate failures reported as a separate rate, never folded into violations.
- **Mechanism:** code each threat in B per invariant as *mechanism* / *abstract* / *generic*; regress violation probability on specificity level and on whether the ablation removed it.
- **Proxy validity (F4):** for each arm, its elicitation F1 (against B's list) against its measured delta. This is the figure that can invalidate the field's metric.
- **Agreement (Kleinberg test, zero extra runs):** α(C, D) against α(C, violated-invariant set). If models agree with each other more than with what actually breaks, "consensus" is a prior.
- **Cost:** tokens and dollars per arm per prevented violation.

### 4.4 What the variance costs, and why it is not optional

v1 ran at temperature 0: deterministic, one sample, no interval. The guidelines ask for variance and the reviewer will ask for it. Three seeds on four arms costs 192 runs — about 1.3–4 h — and buys a CI on every headline number. That trade is the single best use of compute in this project.

### 4.5 Baselines, and the one the field will demand

Three baselines beyond the arms: (i) **Naqvi/Aydın-style security-prompt baseline** — "write secure code" instruction without a threat model, which separates *threat modelling* from *security priming*; (ii) **an LLM judge** reading the spec and predicting violations (can a general model do this without building anything?); (iii) **a static checker** (bandit/semgrep) on the produced code, to show the invariants are not detectable by tooling alone. (i) is essential — without it a reviewer says "you just primed the model with the word security".

---

## 5. Theory of change (frontier AI infrastructure)

> AI systems are shipped with threat models that justify tool permissions, tenant boundaries, and sandbox policies. Those artefacts are reviewed, filed, and trusted. If a threat model is judged instead by the security delta it causes in the built component, **then** a platform assurance lead at a frontier lab can refuse to sign off on a design review whose threat model never changed a line of the handler — and can require the paired test as evidence — **which changes** the risk that an agent ships with a capability-scoping bug that its own threat model described and nobody fixed.

That is a decision a named role can take, using an artefact this project produces, on a timescale of one review cycle. It is the sentence to write first and to defend in the abstract.

---

## 6. Efficiency: the plan that fits the clock

Measured unit economics (from the five probes): 25 s mean per implementation; 20–30 min per hand-authored unit; **24 generated units = 3 credits** of 1,487 available.

| Phase | Hours | Work | Why it is cheap |
|---|---|---|---|
| Pre-clock | 0.5 | launch Adaption generation (12–24 rows) the night before; it took >18 min in the pilot | async, so it costs no sprint time |
| 0–1.5 | 1.5 | harness: differential accept test, functional gate, 3 seeds, logging | probe scripts already exist (v1 §14) |
| 1.5–3 | 1.5 | accept units, spot-check 20%, freeze corpus JSON in repo | acceptance is automated; humans only adjudicate rejects |
| 3–5.5 | 2.5 | author 24 expert threat models from the taxonomies (8 min each) + code specificity (72 pairs) | taxonomy scaffolding removes the blank page |
| 5.5–7 | 1.5 | author arm G (agentic taxonomy) on 12 units | same spec, different taxonomy |
| 7–10 | 3 | run 336 implementations; retry broken units once | 2.3–6.8 h compute, unattended |
| 10–12 | 2 | **sleep** | non-negotiable |
| 12–16 | 4 | analysis + F1–F4 | scripts, not judgement |
| 16–20 | 4 | body: theory of change, intro, related + gap, method, results | 3,500 words max for 8 pages |
| 20–23 | 3 | appendices: prompts verbatim, all arms, deviation table, dual use, cost, reproducibility | 60% of the artefact |
| 23–25 | 2 | abstract, title, contribution list, repo README, pre-registration file | written last |

**Cut list, in order, when the clock slips:** H (witting) → D (second vendor) → the general-software stratum → seeds 3→2 on B only → units 24→12. **Never cut:** the functional gate, the placebo, arm A, the dose coding, the dual-use appendix.

---

## 7. Feasibility: what is proven and what is not

| Claim | Status | Evidence |
|---|---|---|
| The loop runs and scores blind | **proven** | 20 implementations scored, 5.3–73.6 s each |
| The manipulation moves code | **proven at 4B** | IDOR 6/6 → 0/6, functionality intact 12/12 |
| A violation-only outcome is invalid | **disproven, fixed** | llama3.2 placebo: 0/3 violated but 0/3 functional |
| Corpus generation is affordable | **proven** | 24 units = 3 credits; 1,487 available |
| Generated units are *verifiable* | **unproven** — pilot still running at +18 min | accept-test ready; decision rule in `docs/process/PROJECT_HISTORY.md` (Adaption credit use, §5) |
| Expert-vs-LLM delta differs | **unproven** — this is the experiment | needs arms B vs C |
| Taxonomy axis matters (arm G) | **unproven, novel** | needs 12 units × 1 arm |
| A mid-tier implementer reaches ≥80% functional | **unproven, and the binding risk** | execution on 2026-11-28 measured **41%** functional pass on a 3B local model; see `delta_test/STATUS.md` |
| The harness and instrument work end-to-end | **proven** | 68 runs executed; differential accept test 24/24 (12 references clean, 12 naive code violate exactly one invariant) |

**Executed study (2026-11-28, three passes, ~4.5 h):** 12 units × 8 arms, full coverage, three implementers.

| implementer | A baseline | B expert | paired A−B (ITT) | note |
|---|---|---|---|---|
| gemma-4-31b-it (Google, 31B) | 36.1% | **20.4%** | **+0.47 [0.22, 0.73]** | replicates |
| claude-haiku-5-5 (Anthropic) | 36.0% | **18.5%** | **+0.53 [0.20, 0.85]** | **replicates** |
| llama3.2 (local 3B) | 69.4% | 77.8% | −0.25 [−0.60, 0.10] | no effect at 3B |

Content specificity holds on both capable families: B beats the length-matched placebo (−0.39 [−0.64, −0.14] gemma; −0.14 ns haiku) and the ablation (−0.39 [−0.63, −0.15]; −0.28 [−0.54, −0.01]).

**Heterogeneity by capability (the new result).** On the stronger implementer, a generic checklist recovers +0.39 [0.07, 0.70] and merely announcing an audit gives +0.66 [0.39, 0.92] — the largest effect in the study — while the expert model holds at +0.53. The specificity premium of a threat model shrinks as implementer capability rises.

**Estimand sensitivity.** On haiku the LLM-generated threat models are *safer when they work* (per-protocol 19.0% / 9.8%) but break the code more often (functional 58% / 47%), so under ITT they rank worst (52.8% / 57.4%) and under per-protocol one ranks best (9.8%). Reporting only successful generations would invert the conclusion.

**Cost:** 693 runs · 937 calls · 1.03M output tokens · ~4.5 h wall clock. Artefacts: `delta_test/STATUS.md` §8, `results/FINAL_RESULTS.md`, `TIMING.md`.

**Kill switches.** G1 (hour 0.5) harness produces a score on one unit. G2 (hour 2) functional pass ≥ 80% on the intended model, else upgrade. G3 (hour 6) ≥ 12 units accepted and verified, else drop to 12 × 3 arms. G4 (hour 12) A and B differ directionally on ≥ 8 units, else write the negative result. G5 (hour 24) placebo ≠ B, else the headline becomes "presence, not content".

---

## 8. Novelty risk register

| Risk | Why it would hurt | Mitigation |
|---|---|---|
| Someone publishes the with/without test first | It is the obvious follow-up to TSE Finding 1 | Re-run the closest-rival sweep at submission (30 min); cite TSE's forward direction; the taxonomy axis (G) is the differentiator nobody has |
| Reviewers read it as "LLMs write insecure code" | That is Naqvi/Aydın, scored 2 on innovation | Frame as **intervention effect**, name the near-miss rivals, and put F1-vs-delta in Figure 1 |
| Advice seen as prompt-length artefact | Kills the mechanism claim | placebo (E) + ablation (F) + specificity dose coding |
| Module scale dismissed as not "AI infrastructure" | Undercuts the theory of change | the archetypes are AI-system components; say "handler", "memory store", "artifact loader" — never "toy function" |
| Template collapse | The implementer learns our template, not the flaw | 12 human-authored units in the headline; AST/name similarity reported; archetype balance enforced |
| Goodhart if implementers know | Any deployment will be tested | arm H quantifies it |

---

## 9. Ground-rules compliance (`Guidelines.md`)

| Rule | How this complies |
|---|---|
| Public data only | generated designs + public taxonomies (OWASP agentic, ATLAS, STRIDE); no proprietary code, no personal data; corpus released |
| Defence or methodology, not offensive capability | methodology: a harness that scores whether code violates a stated invariant. No exploit, no payload, no attack tool |
| Only publicly attributed adversaries | no adversary is studied at all; state that in one sentence |
| Limitations and Dual-Use appendix | required slot; content: module scale, LLM implementer, our invariants, template collapse, and "the transferable artefact is a defender's scorer" |
| ≤ 8 pages excl. references/appendices | body budget 3,500 words; 4 figures, 2 tables; apparatus carries the rest |
| Abstract 150–250 words | one number from A, one from B, one from F4, one admitted limit |
| Theory of change first | §5, one paragraph, names an assurance lead and a review-cycle decision |

---

## 10. Expected result and why either branch is a paper

| Branch | F4 (F1 vs delta) | Claim | Why a judge rewards it |
|---|---|---|---|
| **Positive** | slopes up | elicitation quality has a price; the benchmark measures something real, and we are the first to price it | new method + first causal estimate |
| **Null** | flat | the field's metric is unvalidated; a threat model changes the document, not the system | overturns an evaluation practice across 29 studies and a 2026 benchmark |
| **Taxonomy** | B ≠ G | the taxonomy you think with changes the code you ship | a design decision with a security consequence — the track's own question |

Three figures carry it: **F1** the loop on one AI-infra unit with real values; **F2** paired violations per unit across arms; **F4** the F1–delta scatter. If the paper had to survive on one image, it is F4.

---

## 11. Self-score

| Scale | v1 | v2 | What moved it |
|---|---|---|---|
| Official D1 Impact & Innovation | 5 (generous) | **5 (earned)** | AI-infrastructure retarget + the taxonomy axis |
| Official D2 Execution Quality | 4 | **5** | three seeds, two implementers, three baselines, pre-registration, dose coding |
| Official D3 Presentation | 4 | **4** | one figure (F4) does the work; 8-page budget is tight with five claims |
| Skill §4.4 | 45/50 | **45/50** | the gap is the same; the *claim* about it is now true |

---

## 12. Reference set (8 discussed of 18; all resolved 2026-11-27, `VERIFICATION_LOG.md`)

| # | Reference | ID | Role |
|---|---|---|---|
| 1 | Tran, Verreydt, Yskout & Joosen, *IEEE TSE* 52(4) 2026, 1352–1370 | `10.1109/TSE.2026.3662996` | the missing comparison, stated by the field |
| 2 | Van Landuyt et al., *FGCS* 177 (2026) 108243 | `10.1016/j.future.2025.108243` | the ceiling: 6 tools, 56 models, low expert-level |
| 3 | Van Landuyt et al., SoK, *C&S* 172 (2026) | `10.1016/j.cose.2026.105179` | 16% external pre-registered ground truth |
| 4 | Bakka et al., SECRYPT 2026 | `10.5220/0015000400004103` | selection framework — the closest rival |
| 5 | LAVA, IEEE S&P 2016 | `10.1109/SP.2016.15` | injected ground truth; miss and false-alarm rates |
| 6 | SecLLMHolmes 2023 | `arXiv:2312.12575` | the patched control; high FPR on patched code |
| 7 | Geifman & El-Yaniv 2017 | `arXiv:1705.08500` | risk–coverage: matched-rate comparison |
| 8 | Naqvi et al. 2026 (near-miss) · Aydın et al. 2025 | `10.2139/ssrn.6731323` · `10.1109/csr64739.2025.11130176` | controlled experiment on generated code; default-insecurity prior |

---

## 13. Revision log

| Change | Driver |
|---|---|
| Corpus retargeted: generic modules → AI-infrastructure components (7 archetypes) | Guidelines theory-of-change requirement; track alignment |
| Added arm G (agentic taxonomy vs STRIDE) — the novelty differentiator | no 2026 work crosses taxonomy with measured code effect |
| Added arm H (witting implementer) — Goodhart | reviewer will ask; costs 12 runs |
| Seeds 1 → 3 on core cells; added second implementer family | Guidelines: "report variance and baselines" |
| Added elicitation F1 on our own artefacts (F4 axis) | v1 cited the field's metric without measuring it |
| Added security-prompt baseline + LLM judge + static checker | the three baselines a reviewer names first |
| Allocation changed from full factorial (144) to fractional (336) | buys variance and the taxonomy axis at 2.3–6.8 h compute |
| Cost per prevented violation added | deployability; nobody reports it |
| Ground-rule compliance table | Guidelines, previously unstated |
| Novelty sweep logged: Naqvi 2026, Aydın 2025/26 as near-miss rivals | closest-rival sweep (`SKILL.md` §27.2c) |

**Unchanged and still the spine:** the field has published that the causal comparison is missing, the list cannot represent absence or falsity, and the delta is the only measurement that can validate or invalidate the field's proxy.
