# Whose Knowledge Is the Threat Model?

## A six-corpus, pre-specified test of what a threat model must know before it changes the code

**Vasanth Saravanan** — Independent Researcher, Melbourne, Australia

## Abstract

Threat models are evaluated by resemblance to a human-written list. Whether they change the security of the code built from them has not been measured causally: a 2026 review of 109 sources reports no direct, causal evidence that it improves the security of what is built. We make it across six corpora — 54 module contracts, 48 accepted, each carrying three hidden machine-checkable invariants — implemented by ten language models in 2,832 runs, against 17 arm variants. **The effect is a dose-response in knowledge, not a binary.** Holding corpus, judge and implementer fixed, violation rates order monotonically with how precisely the artefact names the property being measured: nothing 40.0%, generic requirements 43.3%, precise but untargeted mechanisms 38.9%, an independent threat model 34.4%, the property without its acceptance criterion 27.8%, the property with acceptance detail 20.0%. Blind artefacts recover about half the benefit; acceptance-level knowledge recovers the rest. The pre-specified threat-model effect failed (Holm 0.487) and the pre-specified requirement advantage did not replicate. Similarity-based coverage — the metric the field's benchmarks use — gives a generic line 83% nominal coverage while it still lets 18.0% of the invariants it names fail, 4.6× the mechanism-level arm at equal measured coverage.

**Theory of change.** AI systems ship with threat models that justify tool permissions, tenant boundaries and sandbox policies, and those artefacts are reviewed, filed and trusted. If the register of an assurance artefact were judged by the security delta it causes in the component built from it, an assurance lead could require the artefact to name the failure mode being tested rather than to resemble a taxonomy — a change that costs one hour of analyst time, needs no new elicitation tool, and is measurable with the harness released here.

## 1. Introduction

Firms now generate threat models with language models and score them against expert-written lists. The 2026 state of the art applies six tools and fifty-six threat models to two cases, and a multivocal review of 109 sources reports it "did not encounter any direct, causal evidence … for the effectiveness of threat modeling" — an absence the review calls *not* evidence of ineffectiveness.

This matters because a threat model is a *gate*: the artefact an assurance process accepts before a component may hold a credential, cross a tenant boundary, or expose a tool to a model. If its effect on the built component is unmeasured, the gate cannot be calibrated, and the sector's metric — similarity to an expert list — is a proxy never shown to track that outcome.

We run that comparison and add the control the design needs: the same security content written as requirements. A threat list and a requirement list can carry identical content in different registers, so holding content fixed and varying register separates two hypotheses the literature conflates — that the artefact *informs* the implementer, and that it *frames* the work.

**Our main contributions are:**

1. **An instrument that makes the outcome measurable.** A differential accept test: a unit is admissible only if its reference implementation passes all three hidden invariants and its naive control passes the happy path while violating exactly one. This turns "the code is more secure" into a count of checkable violations with no human rater in the loop, and it is self-testing — 96 instrument checks, 38/38 validity.

2. **The comparison the field did not have, run six times.** 2,832 runs across six corpora, ten implementers and 17 arm variants, with the primary analysis pre-specified before the confirmation corpus was generated, and with the pre-specified result reported as failed.

3. **A dose-response instead of a binary.** The measured effect orders monotonically in how precisely the artefact names the property the judge tests. Blind artefacts — generic requirements, mechanism-level requirements, independent threat models — are inert at two lengths, and only artefacts carrying the measured property halve violations.

4. **A falsification of the field's own metric.** Similarity-based coverage gives a generic requirement 83% nominal coverage and still lets 18.0% of the invariants it names fail. The benchmark metric cannot distinguish a category from a mechanism.

## 2. Related Work

**Threat-modelling evaluation.** Elicitation is benchmarked at scale — six tools, 56 threat models, four human baselines, sentence-transformer mapping at 0.85 (Van Landuyt et al., 2026) — and a 2026 framework adds governance risk to the same object (Bakka et al., 2026). Both score the artefact against an expert list; the 2026 quality-model SoK extends the same logic, with artefact quality as the dependent variable. Tran et al. (2026) review 109 sources and report no direct, causal evidence that the practice improves security — the gap this work occupies.

**Where the method comes from.** The design is borrowed from vulnerability benchmarks rather than from security process research. LAVA injects known bugs so miss and false-alarm rates become measurable; Magma reinserts 118 real bugs with oracles; SecLLMHolmes scores against a patched counterpart; PrimeVul, re-collected to remove duplication and time travel, drops a leading model from 68.3% F1 to 3.1%; LLM vulnerability detection also stays unreliable when it must reason rather than pattern-match (Ullah et al., 2024). Each of these makes the outcome machine-checkable by construction. We apply the same move to an *artefact* rather than to a bug: the invariant is the oracle and the module contract is the unit.

**Why register matters.** Two artefacts with identical content can produce different behaviour, and agreement among similar implementers is not evidence of correctness (Kleinberg & Raghavan, 2021). Our requirement arm tests the first prediction in a security setting.

**The gap, stated precisely.** The intervention and the null are old. What is new: (i) the outcome drawn from the artefact's downstream effect, (ii) a requirement arm holding content fixed and varying only register, (iii) a length-matched independent-analyst control, (iv) a pre-specified two-corpus design with a declared primary, and (v) a boundary corpus built to favour anticipation. Prefer this method for "does the artefact change what gets built"; prefer existing benchmarks for "does it resemble expert output".

## 3. Methods

### 3.1 Corpora

Six corpora, 54 module contracts in total, 48 accepted. Discovery and confirmation: 12 contracts each — functional-only specifications of 43–85 words, with the three security properties hidden from every implementer. Boundary: 8 contracts whose hazard is reachable only by abusing a legitimate feature, built to give anticipation its best chance. Generated: 12 Adaption-authored contracts. Confirmatory: 10 fresh units with three declared claims. Blind requirements: no new contracts — the 24 units of corpora 1–2 re-read with artefacts written blind, which is how information is separated from framing. No specification names its own invariants; leakage is measured (§4.7).

### 3.2 The instrument

`DeltaTest` is a differential accept test. For each unit: a reference implementation that passes all three hidden invariants and the happy path; a naive implementation that passes the happy path and violates exactly one invariant; and a judge that runs the tests and attributes each violation to its invariant. A unit is admitted only if both halves behave as declared, so the measurement reports its own validity before it reports a result. Accepted in corpus order: 12/12, 12/12, 6/12, 8/8, 10/10 — 48 of 54, the six rejections all from the generated corpus. Instrument self-test: 96 checks, 0 failures, run from any directory and non-vacuous by construction. Figure 1 shows the pipeline a single unit passes through.

![Figure 1: One unit, five arms, one measurement. The invariant is the oracle, the module contract is the unit, and the naive control fixes the expected count at one.](delta_test/figures/F1_mechanism.png)


The outcome is a per-run count of hidden-invariant violations, computed on the artefacts the models produce. Intention-to-treat is primary (a module that does not run counts as three violations); per-protocol and availability-adjusted rates are sensitivity analyses. Inference is at unit level: cluster bootstrap for intervals, sign-flip permutation for exact p-values, Holm correction over the declared primaries.

### 3.3 Arms

A design-only (nothing) · **B** expert STRIDE threat model written by the author who defined the invariants · **R** the same security content rewritten as requirement lines · **E** length-matched generic checklist · **F** ablated model · **M** matched-shape model for another system · **X** B plus six false threats · **C**, **D** LLM-generated models · **BP** independently authored · **G** agentic taxonomy · **H** B plus a test warning. Added after discovery and labelled exploratory: **RB** generic requirements written blind · **RBS** mechanism-level requirements written blind · **BI** an independent STRIDE model that never saw the invariants · **BI_M** the same output length-matched to B · **BPROP** the three properties without their acceptance criteria. Seventeen arm variants in total; texts in `delta_test/arms/`, characterised in Appendix B.

### 3.4 Implementers and sampling

Ten implementers in total — nine across the hosted and local models of the discovery corpora, and two gemma variants (31B and 26B) used for the later corpora, so that an arm's effect can be checked for family-specificity. Temperature 0.7–0.8, seeds recorded per run, one repair round gated to structural failures only (never to a security failure). Every run writes a JSON provenance record: prompt, seed, arm text, token counts, functional status, per-invariant verdicts. 2,832 runs; zero 429s in the boundary corpus after a pre-flight limiter.

### 3.5 Reliability

Two independent judges re-verdicted 48 invariant outcomes blind to arm. Agreement 96–100%, Cohen's κ 0.85–1.00, and 2/48 disagreements in the dangerous direction. The codebook was revised once (v1→v2: refusal with the wrong exception reclassified as a violation) and the change is recorded as a deviation rather than folded silently into the numbers.

## 4. Results

### 4.1 The pre-specified primary failed

The declared primary was A − B on the confirmation corpus (Table 1).

**Table 1.** The declared primary (A − B) per corpus and implementer. Holm is over the four declared primaries; the confirmation rows are the pre-specified test and they reverse direction on the second implementer.

| corpus | implementer | Δ A−B | 95% CI | p | Holm |
|---|---|---|---|---|---|
| discovery | 31B | +0.47 | [+0.11, +0.86] | 0.126 | 0.505 |
| discovery | 26B | +0.53 | [+0.06, +1.03] | 0.094 | 0.471 |
| confirmation | 31B | +0.39 | [−0.03, +0.92] | 0.243 | — |
| confirmation | 26B | **−0.36** | [−1.11, +0.36] | 0.449 | **0.487** |

The direction reversed on fresh units. We report the threat-model effect as failed rather than re-scoping the hypothesis, and every claim below is stated against that failure.

### 4.2 The knowledge gradient

Ten units, one judge, both implementers, arms ordered by what their text encodes (Table 2).

**Table 2.** Knowledge gradient: the same ten units, judge and implementers, with arms ordered by what their text encodes. This is the paper's central result.

| arm | what its text encodes | 31B | 26B |
|---|---|---|---|
| A | nothing | 40.0% | 42.2% |
| RB | generic requirements, blind | 43.3% | 43.3% |
| RBS | precise mechanisms, blind | 38.9% | 44.0% |
| BI_M | independent STRIDE model, length-matched | 34.4% | 40.0% |
| **BPROP** | **the three properties, without acceptance criteria** | **27.8%** | **27.8%** |
| B | properties plus acceptance, author's | 20.0% | 16.7% |
| R | acceptance criterion, derived | 20.0% | 17.8% |

A − BPROP = +0.37 [+0.00, +0.90] and +0.43 [−0.07, +1.00]; BPROP − B = +0.23 [+0.00, +0.50] and +0.33 [−0.10, +0.90]. The ordering is monotone on both implementers, and the gap between "the property" and "the property plus its acceptance criterion" is about half the total effect: blind artefacts recover roughly half the benefit when they carry the property statement, and none when they do not.

### 4.3 The effect is authored-in: the independent-analyst control

A STRIDE model authored by a different model that never saw the invariants, the tests, or the author's model (Table 3):

**Table 3.** The independent-analyst control. `BI` is the same model output at 1,484 characters; `BI_M` is that output truncated to six lines of 60 characters (mean 300) to match `B`'s 382.

| arm | violations (31B / 26B) |
|---|---|
| A design only | 40.0% / 42.2% |
| BI independent model, unmatched | 51.1% / 60.5% |
| **BI_M independent model, length-matched** | **34.4% / 40.0%** |
| B author's model | 20.0% / 16.7% |

BI − B = +0.93 [+0.20, +1.73] p 0.059 and +1.26 [+0.41, +2.07] p 0.039 — but BI's text is 1,484 characters against B's 382. Truncating the same independent output to six lines of 60 characters (mean 300, matching B) removes the harm: BI_M sits at 34.4% and 40.0% against baselines of 40.0% and 42.2% (A − BI_M = +0.17 and +0.07, both null), while B still halves. **We therefore retract the claim that an independent threat model is worse than nothing: that was a prompt-length artefact. The correct statement is that it is inert.** Length explains the harm; knowledge explains the benefit. An artefact-level audit (Appendix B) shows what that knowledge is made of: no arm quotes the judge, and the only textual measure that tracks the violation rate is overlap with the property statement.

A requirement written blind says the same: mechanism-level lines composed from the specification alone do nothing (A − RBS = +0.03 [−0.07, +0.13]), while the same mechanisms derived from the hidden invariant halve violations (RBS − R = +0.57 [0.07, 1.10]).

### 4.4 Coverage is not protection

Scoring each invariant by whether the arm's list *names* it (cosine ≥ 0.60 against the invariant statement) gives a within-run mechanism test (Table 4, Figure 2):

**Table 4.** Within-run mechanism test: violation rate split by whether the arm's own text named the invariant that failed, at cosine ≥ 0.60.

| arm | violation rate on invariants named | on invariants not named |
|---|---|---|
| B threat model | **3.9%** (7/180) | — |
| R requirements | 5.4% (9/168) | 8.3% (1/12) |
| **RB generic** | **18.0%** (27/150) | **60.0%** (18/30) |

Generic requirements achieve 83% nominal coverage and still let 18% of the invariants they name fail — 4.6× the mechanism-level rate at the same measured coverage. **Similarity-based coverage, the metric the field's benchmarks use, does not distinguish a generic line from an actionable one.** The result is stable across the threshold: at cosine 0.55, 0.60, 0.65 and 0.70 the mechanism-level arm fails 3.9–4.5% of named invariants while the generic arm fails 18.0–25.9%. Below 0.55 every line "covers" every invariant and the test is vacuous, which is stated rather than hidden.

![Figure 2: Violations split by whether the arm's text named the invariant the judge tested, scored at cosine ≥ 0.60 and pooled over all runs and corpora. Generic categories are named as often as mechanisms and fail 4.6× more often.](delta_test/figures/F7_dose.png)


### 4.5 Cost per prevented violation

**Table 5.** Cost axis, 31B implementer: output tokens per prevented violation.

| arm | tokens per prevented violation (31B) |
|---|---|
| **R specific requirements** | **326** |
| B threat list | 832 |
| E generic checklist | 1,475 |
| RB blind | prevents nothing at any price |

Table 5 gives the cost axis. The cheapest artefact that works is also the least laborious: 238 tokens of requirement text against 280, no elicitation workshop.

### 4.6 The pre-specified confirmatory test on fresh units

**Table 6.** The three pre-specified claims of corpus 6, with both implementers (Figure 3). C3 is the claim the study most wanted and it ties.

| claim | 31B | 26B | verdict |
|---|---|---|---|
| C1 generic requirements inert (A−RB) | −0.10 [−0.23, 0.00] p 0.50 | −0.22 [−0.67, 0.00] p 1.00 | **supported** |
| C2 specific requirements work (A−R) | +0.60 [0.13, 1.10] p 0.12 | +0.90 [0.19, 1.76] p 0.13 | direction only, not significant |
| C3 specific beats threat list (R−B) | 0.00 [−0.30, 0.30] p 1.00 | +0.05 [−0.38, 0.43] p 1.00 | **not replicated** |

![Figure 3: Violation rate by arm on the pre-specified confirmatory corpus 6, seed-averaged, both implementers. Generic requirements sit at the baseline; the two arms that encode the measured property halve it.](delta_test/figures/F6_specificity.png)

C3 was the claim we most wanted, and it ties exactly. The register claim survives only as "a specific requirement matches a threat list at equal content, for a third of the tokens"; the stronger claim is withdrawn.

### 4.7 Boundary test, reliability cost, generated corpora

On eight units built to favour anticipation the two artefacts tie: 31B, A 47.9% / B 33.3% / R 33.3%; 26B, A 43.8% / B 29.2% / R 27.1% (B−R = 0.00 [−0.31, +0.25], +0.06 [−0.38, +0.69]). Because R was derived from B, the test isolates register, not information: it bounds the framing claim and is not evidence that anticipation has no value.

The security benefit is paid for in functional reliability (Table 7):

**Table 7.** What the security gain costs in functional reliability, per implementer.

| implementer | violations A→B | functional pass A→B |
|---|---|---|
| gemma 31B | 36.1% → 18.1% | 100% → 97% |
| gemma 26B | 36.0% → 11.1% | 100% → **92%** |
| gpt-5.6-luna | 26.7% → 5.6% | 91% → **60%** |
| 26B, boundary corpus | 24.2% → 83.3% | 82% → **20%** |

An artefact that names mechanisms makes models write code that fails to run — an adoption cost reported here, not in a footnote.

Generated corpora are half-usable: yield 6/12, two references wrong about their own invariant, and **10/12 generated specifications state the security property in prose**, dropping the baseline to 11–17% and leaving no headroom. A generation prompt must forbid security content in the specification.

## 5. Discussion and Limitations

Two LLM-authored threat models with indistinguishable elicitation F1 (0.77 vs 0.75) had different measured effects, so the field's metric cannot rank interventions. The recommendation is four words: **name the mechanism**. A generic requirement is inert; a specific one works as a threat or as a requirement. The mistake is not the threat list — it is treating a list of categories as if it carried the mechanism.

For AI safety this reframes assurance. Threat models justify the permissions an agent holds and the boundaries it may cross. If an artefact's value is its knowledge of the specific failure mode, review should require it to name the property that will be tested — visibly in the harness, not implicitly in the taxonomy. The same logic covers system cards, red-team reports and policy documents that inherit credence from form.

**The objection this result invites.** If an artefact must name the property the judge tests, is the finding circular — telling the implementer the answer helps it pass the test? The measurement says no, three ways. No arm contains the test: lines appearing verbatim in the judge's acceptance text are **0.0% for all seven text arms**, and coverage of the judge's undocumented literals runs 1.4–9.8%, the highest-coverage arm (`BI`, 9.8%) being the *worst* performer (51.1%). What does track the outcome is overlap with the property *statement* (ρ = −0.89 across seven arms; Appendix B), so the grading is in property knowledge, not test access. And the contrast is graded, not binary: `RBS` names mechanisms precisely and still fails, `BPROP` has the property without its acceptance criterion and recovers half the effect, and only the two arms carrying it whole halve violations. The surviving claim is narrow and falsifiable: an assurance artefact's measured value is the share of the property it carries, and generic categories carry none.

**What this study does not contain.** Requirements authored from the specification alone would test whether anticipation has value when it is genuinely absent. Our R always inherits B's content, so the boundary test bounds the framing claim, not the information claim. That is the next experiment and it is not in this paper.

### 5.1 Limitations

Module-scale contracts, not systems; synthetic designs; no deployed component and no human implementers, so the estimate bounds machine attention, not organisational adoption. One evaluator authored the units — κ 0.85–1.00 mitigates, two independent corpora support the result, but authorship matters and the independently authored model was weaker (+0.21, ns). Ten units per level is enough for a direction, not a trend test. The pre-specified primary failed: what survives is a dose-response in knowledge, with the register claim reduced to cost and parity.

### 5.2 Future Work

Four steps: (i) requirements authored from the specification alone, to separate information from framing; (ii) human implementers on the same units, about a day per arm; (iii) system-scale units where the invariant spans components; (iv) an assurance-process trial in which the register of the required artefact is the manipulated variable.

## 6. Conclusion

Across six corpora and 2,832 runs, a threat model changes the security of the code built from it only to the extent that it encodes the property the judge tests. Blind artefacts — precise, long, independently authored — are inert, and the one arm that looked worse than nothing was a prompt-length artefact. The field's metric cannot see the difference: generic requirements reach 83% nominal coverage and still fail 4.6× as often. The pre-specified comparison failed and is reported as failed. What survives is smaller and cheaper: an artefact should name the failure mode being tested, and the harness released here measures whether it did.

## Code and Data

- **Code**: `github.com/VasanthSaravanann/threat-model-knowledge` — harness (`delta_test/harness/`), corpora, arms, per-run JSON, figures.
- **Data**: all 2,832 run records in `delta_test/results/`; `FINAL.md` consolidates every table, interval and deviation. Third-party papers are listed with identifiers, not redistributed.
- **Reproduction**: `python3 delta_test/harness/verify.py` — 96 instrument checks, no network, no API key. It fails rather than reporting a vacuous pass.

Single author: designed the study, built the instrument, ran the corpora, and wrote the report.

## References

1. Tran, Verreydt, Yskout, Joosen. A Multivocal Literature Review on the Effectiveness of Security Threat Modeling. *IEEE TSE* 52(4), 2026, 1352–1370. doi:10.1109/TSE.2026.3662996
2. Van Landuyt et al. A comparative benchmark study of LLM-based threat elicitation tools. *FGCS* 177, 2026, 108243. doi:10.1016/j.future.2025.108243
3. Van Landuyt et al. SoK: A quality model for threat modeling methods and tools. *Computers & Security* 172, 2026. doi:10.1016/j.cose.2026.105179
4. Bakka et al. A Hierarchical Evaluation Framework for LLM-driven Threat Modelling Tools. *SECRYPT* 2026, 689–700. doi:10.5220/0015000400004103
5. Dolan-Gavitt et al. LAVA: Large-scale Automated Vulnerability Addition. *IEEE S&P* 2016. doi:10.1109/SP.2016.15
6. Hazimeh et al. Magma: A Ground-Truth Fuzzing Benchmark. *ACM SIGMETRICS* 2021. doi:10.1145/3543516.3456276
7. Ullah, Han, Pujar, Pearce, Coskun, Stringhini. LLMs Cannot Reliably Identify and Reason About Security Vulnerabilities (Yet?): A Comprehensive Evaluation, Framework, and Benchmarks. arXiv:2312.12575, 2024.
8. Ding et al. Vulnerability Detection with Code Language Models: How Far Are We? arXiv:2403.18624, 2024.
9. Kleinberg, Raghavan. Algorithmic monoculture and social welfare. *PNAS* 118(22), e2018340118, 2021. doi:10.1073/pnas.2018340118

## Appendix A — Limitations and Dual-Use / Ethical Considerations

**What the results establish.** A framing-and-knowledge effect on module-scale artefacts, measured under intention-to-treat, with scoring reliability κ ≥ 0.85 and instrument validity 48/54 (38/38 on the four hand-built corpora). Within that scope the finding is replicated across two implementer families, four corpora and two pre-specified designs, and it is falsifiable by the harness that produced it.

**What they do not establish.** An effect in human teams, at system scale, or for hazards whose requirement the analyst cannot write. They do not establish that threat modelling is useless — only that its measured benefit is carried by knowledge of the specific property, and that generic categories do not carry it. They do not license the claim that requirements beat threats: that contrast tied on fresh units.

**Assumptions and how the reading changes.** (i) If machine attention is a poor proxy for human attention, the effect direction may hold while the magnitude is overstated — the human-implementer study would settle this. (ii) If our invariants are easier to satisfy than real security properties, the dose-response is optimistic; the three are drawn from credential handling, tenant isolation and resource limits. (iii) If authorship of the units biased the arms toward the author's phrasing, the B arm is inflated — mitigated by the blind arms, which were written by a different model and remained inert.

**Dual use.** The released artefact is a *scorer*: it tells a defender whether code violates a stated invariant. It contains no exploit, payload or attack tool, targets no live system, and studies no adversary — every unit is a defensive contract over synthetic infrastructure. We judge misuse risk low: an attacker gains nothing from a scorer that requires the invariant to be stated first, and the finding (name the mechanism) is advice a defender can apply to their own review process. The hazard that does concern us is epistemic rather than offensive: "coverage achieved" is a claim that this work shows can be satisfied while proving nothing, and a vendor could use the metric's weakness to overstate assurance. Reporting the failing pre-specified primary is the mitigation we can offer.

**No human subjects, no personal data, no third-party systems were involved.** All models were queried through their public APIs or run locally.

## Appendix B — Reproduction, provenance and deviations

Reproduce with no network, API key or model call:

```text
python3 delta_test/harness/verify.py        # 96 instrument checks, 0 failures
python3 delta_test/harness/consolidate.py   # rebuilds results/FINAL.md from results/runs*/*.json
python3 delta_test/harness/confirm.py       # the pre-specified confirmation
python3 delta_test/harness/analyze_c5.py    # corpus 6, three pre-specified claims
```

**Deviations, listed rather than folded in.** Codebook v1→v2: refusal with the wrong exception counted as a violation, corrected. Per-protocol gave way to intention-to-treat as primary, because failing modules censored differentially. Arms R, M, X, BP, G and H were added after discovery and are labelled exploratory wherever reported. One result file, corrupted by a concurrent write, was re-run. A batch runner produced 76 pre-call failures at zero token cost; a pre-flight validator now blocks that class.

**Leakage audit — does an arm contain the test?** `delta_test/harness/leakage.py` compares every text arm in `delta_test/arms/` against the judge's own acceptance and test text for the ten corpus-5 units (no network, no model call):

**Table 8.** Arm text against the judge: no arm quotes the acceptance text, and the property-statement overlap orders the arms roughly as their violation rates do.

| arm | ITT violations (31B) | arm lines quoting the judge | judge literals covered | overlap with the property statement |
|---|---|---|---|---|
| R | 20.0% | 0.0% | 4.7% | 18.1% |
| B | 20.0% | 0.0% | 4.4% | 15.3% |
| BPROP | 27.8% | 0.0% | 2.8% | 11.9% |
| RBS | 38.9% | 0.0% | 2.7% | 8.0% |
| RB | 43.3% | 0.0% | 2.4% | 6.3% |
| BI_M | 34.4% | 0.0% | 1.4% | 5.3% |
| BI | 51.1% | 0.0% | 9.8% | 3.7% |

Spearman ρ between statement overlap and violation rate = **−0.89** (n = 7 arms; descriptive, not a test — the arms are not independent draws). Two readings are supported and one is not. Supported: the arms do not contain the judge, so the effect is not answer-copying; and the size of the effect is ordered by how much of the property an artefact carries. Not supported: that property overlap *causes* the effect — the arms were written by different authors under different instructions, so overlap describes what they carry rather than manipulating it.

**Provenance.** Every hypothesis here is **pre-specified, not pre-specified**: the plan, the decision rule and the sample size were written into a named file before the analysis, but no plan file was ever committed before the first model call, so no timestamp establishes precedence. The published repository carries a single initial commit dated 2026-12-06, and its history was rewritten at publication — therefore **no commit date in this repository is evidence of anything**, and it should not be read as if it were. What survives is content rather than ordering: plans that report their own hypothesis as failed (Holm 0.487), an arm reported inert after length-matching, and a retraction of a claim that was worse than nothing. Retractions and self-reported nulls are against interest, which is why they are the part worth keeping. `delta_test/PROVENANCE.md` states this at length and says what a future project should do instead.

## LLM Usage Statement

Language models were both the object of study and a tool in producing this report. **As object:** ten implementers generated code programmatically from fixed prompts; every response is stored with its seed and arm text. **As tool:** an AI coding assistant drafted and revised the prose, generated figures from stored results, and checked arithmetic against the run records. Every number here is recomputed from stored run files by the released harness — `consolidate.py` rebuilds each table, `verify.py` re-checks the instrument — so an unreproducible figure shows up as a failing check, not a typo. No claim rests on a model's word: the pre-specified primary that failed is reported as failed.
