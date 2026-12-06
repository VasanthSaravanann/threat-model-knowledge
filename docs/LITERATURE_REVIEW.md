# Literature review — what the field knows about threat modelling, and the one experiment nobody has run

**Track:** Threat Modelling (Track 2) · **Window:** 2022–2026, six pre-2022 exceptions (§0.2)
**Corpus:** 15 PDFs in `_corpus/threat-modelling-refs/` read in full, + 22 entries in `_corpus/references_given.rtf`, + verified external IDs
**Revision:** **v3 (2026-11-27)** — adds Bakka et al. (SECRYPT 2026) found during the verification sweep; TSE DOI resolved; every identifier re-checked. v2 added Tran et al. (IEEE TSE, 2026) and Van Landuyt et al. (FGCS, 2026), both unread in v1 — **those two moved the gap**. §11–13 here supersede §10–13 of `docs/REFERENCES_PLAN.md`.
**Verification:** 22 arXiv IDs, 21 DOIs, 15 PDFs, 22 given entries checked — full log in `docs/VERIFICATION_LOG.md`, summary in §17.
**Method:** assumption extraction, not topic summary. For each work: *what does it assume, who relies on it, has anyone tested it.*
**Labels:** every number is quoted from a paper in the folder, or marked **[inference]** / **[target]** (a number to be produced, not a result).

---

## 0. Scope and inclusion rule

### 0.1 Why four years

Threat modelling changed substrate in 2023: the evaluated object moved from *a method a human applies* to *an artifact a model generates*. Pre-2023 work is still cited for definitions, not for evidence.

- **Include** 2022–2026 work reporting evidence about threat modelling or about the evaluation of security models.
- **Admit a pre-2022 work only if load-bearing** as: the ancestor of the method, the ancestor of the null/test, or the imported theory.

### 0.2 The seven admitted exceptions

| Work | Year | Role | Why it cannot be dropped |
|---|---|---|---|
| Shostack, *Threat Modeling: Designing for Security* | 2014 | method ancestor | STRIDE's origin; else you cite a tool as the ancestor of a method |
| LAVA (IEEE S&P) | 2016 | **test ancestor** | the only clean statement that without injected ground truth you cannot measure miss *or* false-alarm rate |
| Geifman & El-Yaniv | 2017 | **null ancestor** | risk–coverage; the matched-rate comparison the field lacks |
| Guo et al. | 2017 | measurement ancestor | confidence ≠ correctness; why "N threats" needs a threshold |
| Xiong & Lagerström | 2019 | method-class ancestor | 54 publications; the map of what "threat modelling method" covers |
| Kleinberg & Raghavan (PNAS) | 2021 | **theory imported** | monoculture lowers aggregate quality even when the shared algorithm is individually better |
| Magma (SIGMETRICS) | 2021 | test ancestor | 118 reinserted bugs + oracles: how to build a curated ground truth |

Excluded: tool repositories and values documents (Threat Modeling Manifesto, STRIDE GPT, Threagile, MITRE ATLAS) — cited where the tool is *used*, never as evidence. The SL5 Standard documents (Thiergart et al., 2026) — not retrievable in arXiv, Crossref or web search.

---

## 1. The corpus at a glance

| # | Work | Year | Venue | Stream | What it reports |
|---|---|---|---|---|---|
| 1 | Xiong & Lagerström | 2019 | Computers & Security | S1 method | SLR, 54 publications; the field "lacks common ground" |
| 2 | Granata & Rak | 2023 | Software Quality J. | S1 method | 55 studies; 4 open-source tools compared on a case |
| 3 | Van Landuyt et al., SoK quality model | 2026 | Computers & Security 172 | S1 evaluation | 29 empirical studies; 28 quality factors; ground-truth audit |
| **4** | **Tran, Verreydt, Yskout, Joosen** | **2026** | **IEEE TSE 52(4) 1352–1370** · `10.1109/TSE.2026.3662996` | **S1 effectiveness** | **109 sources; zero causal studies (§2.4)** |
| **5** | **Van Landuyt, Mollaeefar, Raciti, Verreydt, Kalash, Bissoli, Preuveneers, Bella, Ranise** | **2026** | **FGCS 177, 108243** · `10.1016/j.future.2025.108243` | **S2 ceiling** | **56 threat models, 6 tools, 4 human baselines, 2 cases (§3.2)** |
| 6 | ThreMoLIA (Jedrzejewski et al.) | 2025 | ESEM · `10.1109/esem64174.2025.00068` | S2 tools | LLM tool for LLM-integrated apps; measurement framework + benchmark, partly validated |
| **6b** | **Bakka et al.** | **2026** | **SECRYPT, 689–700** · `10.5220/0015000400004103` | **S2 evaluation** | **Goal-Question-Metric framework over performance + governance risk, for tool selection (§3.5)** |
| 7 | PILLAR (Mollaeefar et al.) | 2025 | EuroS&PW | S2 tools | LINDDUN automated; DFD from prose; multi-agent role simulation |
| 8 | ASTRIDE (Bandara et al.) | 2025 | arXiv 2512.04785 | S2 tools | STRIDE + agentic-AI threats from architecture diagrams |
| 9 | Elsharef et al. | 2024 | AISCC | S2 tools | LLM assistance for threat modelling |
| 10 | Yao et al. | 2024 | ACSACW | S2 tools | formal trust + threat modelling with LLMs |
| 11 | Sammouri et al. | 2025 | SSRN | S2 tools | threat tool with CAPEC semantic retrieval |
| 12 | Kwarteng et al. | 2025 | Int. J. Inf. Security | S2 user study | medical-device TM + CyberLlama2, with practitioners |
| 13 | AbdulGhaffar & Matrawy | 2025 | arXiv 2505.04101 | S2 eval | LLMs sort 5G threats into STRIDE — classification accuracy |
| 14 | Pourhanifeh et al. | 2026 | arXiv 2605.10808 | S2 eval | same 5G STRIDE task; general vs domain-adapted, decoding settings |
| 15 | SEVEN-LLM | 2024 | arXiv 2405.03446 | S3 CTI | 28-task bilingual CTI instruction corpus + benchmark |
| 16 | CTINexus | 2024 | arXiv 2410.21060 | S3 CTI | ICL knowledge graph, 150 reports; F1 87.65 triplets |
| 17 | CTIBench | 2024 | arXiv 2406.07599 | S3 CTI | benchmark for LLMs on CTI tasks |
| 18 | SecLLMHolmes | 2023 | arXiv 2312.12575 | S4 forensics | 228 scenarios, 8 LLMs: high FPR; patched code still flagged |
| 19 | PrimeVul | 2024 | arXiv 2403.18624 | S4 forensics | 68.26 F1 → 3.09 F1 when the benchmark stops leaking |
| 20 | LAVA | 2016 | IEEE S&P | S4 forensics | thousands of injected bugs; miss/FA rates need ground truth |
| 21 | Magma | 2021 | SIGMETRICS | S4 forensics | 118 reinserted bugs, 7 programs, an oracle each |
| 22 | Kleinberg & Raghavan | 2021 | PNAS | S5 theory | monoculture lowers aggregate quality |
| 23 | Bommasani et al. | 2022 | NeurIPS | S5 theory | component-sharing ⇒ outcome homogenization |
| 24 | Geifman & El-Yaniv | 2017 | ICML | S6 statistics | risk–coverage; guaranteed risk by rejection |
| 25 | Guo et al. | 2017 | ICML | S6 statistics | miscalibration; temperature scaling; ECE |
| 26 | NIST SP 800-53 Rev. 5 + COSAiS draft | 2020/2026 | NIST | S7 stake | AI control overlays, incl. design/architecture (SA-17 family) |
| 27 | NIST AI 100-2e2025 | 2025 | NIST | S7 stake | adversarial-ML taxonomy |
| 28 | EU CRA 2024/2847; UNECE R155 + ISO/SAE 21434 | 2024/2021 | regulation | S7 stake | risk assessment as a precondition for shipping |
| **29** | **Naqvi et al.** | **2026** | **SSRN** · `10.2139/ssrn.6731323` | **S4 forensics** | **a controlled experiment on LLM-generated code; the manipulation is model/prompt style, not threat-model presence — the nearest near-miss** |
| **30** | **Aydın et al.** | **2025** | **IEEE CSR** · `10.1109/csr64739.2025.11130176` | **S4 forensics** | **AI-generated JavaScript is insecure by default — the prior behind arm A's baseline** |

Note on provenance: the two decisive 2026 papers (#4, #5) and the SoK (#3) share one group (KU Leuven DistriNet / LIRIS). That is not a criticism; it is useful. The field's centre of gravity has already declared both problems — no causal evidence, and low elicitation performance — which means a submission that answers one of them is answering the field's own agenda, not inventing one.

---

## 2. Stream S1 — the field has measured how it evaluates, and now it has measured whether evaluation means anything

### 2.1 Definitions settled, measurement not

Xiong & Lagerström (2019) review 54 publications and open with the field's own complaint: threat modelling "is a domain that lacks common ground." Their relevant column is *validation*, and the structural finding is that methods are validated by case study, not by measurement. Granata & Rak (2023) add the first real comparison — 55 studies, four open-source tools — but they compare **tools**, not **claims**.

### 2.2 The 2026 SoK quantified the evaluation practice

Van Landuyt et al. (2026) code 29 empirical studies into a quality model. Five numbers matter:

| Measure | Value |
|---|---|
| Empirical studies coded | 29 (34 publications) |
| Distinct quality factors in use | 28, of which only **7** are used in >20% of studies |
| Studies relying on **any** ground truth | 14/29 (**48%**) |
| …ground truth fixed **before** data collection | 8/14 (**28%** of all) |
| …ground truth from **outside** the author team | 5/14 (**16%** of all) |
| Studies with a **single** application case | 11/29 (**38%**) |
| Studies exclusively quantitative *or* exclusively qualitative | 16/29 (**55%**) |
| LLM-based threat-modelling studies in the set | 8, of which only **2** look beyond tool outcome |

Their own take-away: there is "a clear lack of common TM benchmarks that include representative cases with normative expected outcomes", and an "urgent need for published and verified application cases".

So the strongest synthesis in the field reports, in 2026, that only 16% of its empirical studies used a ground truth that was both pre-registered and externally defined.

### 2.3 The trap in that sentence

"No common benchmark" is an anti-gap: benchmarks are infrastructure, and infrastructure without a finding is a dataset release. Building one and stopping repeats the SoK's own recommendation and reads as diligence. Building one **and** using it to overturn a published number is a finding.

### 2.4 The 2026 TSE review removed the floor: there is no causal evidence at all

Tran, Verreydt, Yskout & Joosen (IEEE TSE 52(4), April 2026) conduct a multivocal review of **109 sources** (84 white literature = 77.1%, 25 gray literature, across 59 venues; earliest 2004, activity rising from 2022), coding 27 themes of benefit, challenge and improvement.

Their Finding 1, verbatim:

> "No studies were encountered that provide empirical, causal evidence for the hypothesis that TM enhances software security by comparing security enhancements with and without its use in specific cases."

They are careful about the inference — "this absence of causal evidence should not be interpreted as evidence that TM is ineffective" — and they close with seven future directions, two of which matter here:

> "**4) Leveraging AI in Threat Modeling:** … tasks such as architectural extraction and threat scenario generation."
> "**5) Empirical Studies on the Effectiveness of Threat Modeling:** … Experimental studies, particularly in specific contexts, can help evaluate the effectiveness and reveal both strengths and limitations."

**This is the most useful pair of sentences in the whole corpus.** The field's flagship empirical venue has published, in 2026, that nobody has run the with/without comparison, and has asked for exactly that experiment. Any project that runs it is answering a published call rather than inventing a gap — and a judge cannot dismiss it as an academic exercise.

It also reframes what "threat model quality" means. If elicitation accuracy is not connected to any security outcome, then every recall and F1 number in the field is a *proxy with an unvalidated relation to the thing it is a proxy for*.

---

## 3. Stream S2 — the LLM elicitation wave, and its 2026 ceiling

### 3.1 One evaluation grammar across eight studies

The eight LLM-based studies the SoK codes (Gadyatskaya & Papuc 2023; Yang et al. 2024; Mollaeefar et al. 2025; Erdogan et al. 2025; Schiele & Gadyatskaya 2025; Jeršič et al. 2025; Kwarteng et al. 2025; Buseth et al. 2026), plus the tools in this folder and the two 5G evaluations, share one grammar:

| What is measured | How | The assumption it encodes |
|---|---|---|
| recall against an expert list | overlap with a reference threat list | **an expert list is the ground truth** |
| semantic similarity | Jaccard, cosine, sentence-encoder distance | a threat that *reads like* a reference threat is the same threat |
| counts / category coverage | threats per system; STRIDE buckets filled | more output = more analysis |
| perceived usefulness | practitioner Likert, interviews | the user is the instrument |
| classification accuracy | sorting threats into STRIDE buckets (the 5G pair) | the hard part is labelling, not finding |

### 3.2 The 2026 benchmark is the ceiling — and it is well built

Van Landuyt et al., FGCS 177 (2026) 108243, is the strongest empirical work in the stream, and it must be described accurately because it is the paper to beat and the paper to build on:

- **Scope:** 6 LLM-based threat-elicitation tools (including PILLAR in two variants, ThreatModelCompanion, OWASP Dragon-GPT, and Fabric/Miessler-style prompting over several LLMs), **56 distinct threat models**, **2 complex application cases** (biometric authentication).
- **Baselines:** four, grounded in human threat modellers — novice/student baselines and one expert-mixed baseline.
- **Automation:** threat mapping by sentence-transformer similarity, with a threshold (0.85 for "identical") and a carefully selected encoder — the methodological contribution that makes scale and reproducibility possible.
- **Findings:** generated threats are "somewhat similar" to human-documented threats, but "relative performance is low"; the tools are "particularly inefficient in eliciting the threats on the expert level"; most generated threats fall below the similarity threshold; maximum similarity to baseline threats sits in the **0.61–0.75** band; observed performance differences are attributable **about equally** to the prompting approach (multi-shot, knowledge pre-prompting, role prompting) and to the underlying model's reasoning capability.
- **Their own caveat, which is the crux:** "A tool that generates fewer threats is more likely to have a better result, as opposed to a tool that generates more threats of which only a portion are similar to baseline threats."
- **Threats to validity they state:** tool-selection bias; assistive/interactive tools excluded; tools with non-natural-language output (e.g. attack trees) excluded.

### 3.3 What the ceiling leaves open — stated precisely

The FGCS benchmark computes TP/FP/FN and F1, so "they never measure false positives" would be false and would be caught. What it defines is:

> FP = a generated threat that does not map to a human baseline threat.

That is **disagreement with an expert**, not **falsity about the system**. A threat can be absent from every human baseline and be completely real; a threat can be present in the expert baseline and be impossible in this deployment. Their own caveat — fewer threats scores better — is the acknowledgement that the metric is sensitive to verbosity rather than to truth.

So the open question is not "precision vs expert" (answered, low) but: **is the threat claim true of the artifact?** Nothing in the corpus answers that, and a human list cannot answer it, because a list has no representation for absence.

### 3.4 The closest works and why they are not the answer

- **ThreMoLIA (ESEM 2025)** is the most careful design: a mixed-methods case study to define and validate threat-modelling *metrics*, then a comparative case study against existing practice. It contributes a measurement framework and a benchmark, "partially validated". It does not report a rate that says current tools overstate or understate.
- **PILLAR (EuroS&PW 2025)** automates LINDDUN end to end — DFDs from prose, threat elicitation, prioritisation, multi-agent role simulation. Its evaluation is a worked application, not a rate.
- **The 5G pair (2025, 2026)** are the only papers here that produce a comparable quantity — STRIDE-sorting accuracy — and they are the *same task on the same domain*, twice. The field's only quantitative comparison is about a labelling subtask.
- **Naqvi et al. (SSRN 2026)** run a *controlled experiment* on LLM-generated code security and inclusivity — the closest phrase-match to this project. Read it carefully: the manipulation is the model and the prompt style, and security is one outcome among several. It does not manipulate whether a threat model is present, so it establishes that generated code is insecure (arm A's prior) without testing what changes it. Cite it as the near-miss, not as a rival claim.
- **Aydın et al. (IEEE CSR 2025)** supply the default-insecurity baseline across models and languages. Useful as a prior on arm A, and as evidence that the field already measures *code* security — just never as a function of threat modelling.

**What none of the eight does:** report what a tool says when there is nothing wrong with the system. There is no benign control anywhere in this stream. The SoK's 16% is the aggregate consequence.

### 3.5 A second evaluation framework appeared in 2026 — and it still scores the list

Bakka et al. (SECRYPT 2026, 689–700, `10.5220/0015000400004103`) introduce a Goal-Question-Metric framework for LLM-driven threat-modelling tools, covering both performance and governance risk, explicitly to support **tool selection**. Their framing sentence is the field's own admission: threat modelling "remains largely manual and the value of LLM-driven tools is unclear".

This is the closest work to an evaluation contribution published before us, and it must be cited. It does not close the gap, because it measures **the output** (how well does this tool perform, what governance risks does it carry) rather than **the effect** (does the artifact built from that output have fewer security defects). A selection framework can rank six tools without ever establishing that the top-ranked one prevents anything. That distinction is the paper's job to make, and Bakka's abstract makes it easy: *selection* is the stated purpose.

---

## 4. Stream S3 — CTI extraction: fidelity to a document is not validity of a model

SEVEN-LLM builds a 28-task bilingual instruction corpus and benchmark. CTINexus extracts knowledge graphs from 150 CTI reports across 10 platforms: F1 87.65 on triplet extraction, 89.94 on coarse entity grouping, 90.99 on relation prediction, beating EXTRACTOR by 25.36 F1. CTIBench supplies the task set.

This stream is strong and **orthogonal**. Its target is *did we recover what the document said?* Threat modelling's target is *is this claim about this system true?* A perfect CTI extractor feeds a threat model and leaves it entirely unvalidated. Citing this stream as the ancestor of a validity claim is the most likely category error in a paper that starts from these two PDFs.

Use them as the **input pipeline**: CTI supplies the threat *catalogue*, the system supplies the *applicability*, and nothing in either paper tests applicability.

---

## 5. Stream S4 — the transfer: adjacent security-ML fields already fixed their measurement

| Task | What the audit found | What we take |
|---|---|---|
| **Code vulnerability detection** (SecLLMHolmes 2023: 228 scenarios, 8 LLMs, 8 dimensions) | all models have a **high false-positive rate** and *flag code where vulnerabilities have been patched as still vulnerable*; renaming functions/variables flips 26% and 17% of answers | the **patched counterpart is the benign control**, and it costs minutes |
| **Vulnerability detection at scale** (PrimeVul 2024) | 68.26 F1 on BigVul → **3.09 F1** on a de-duplicated, chronologically split, re-labelled benchmark; existing benchmarks "significantly overestimate" | the incumbent number can be wrong by a factor of 20 unnoticed |
| **Bug finding** (LAVA 2016) | "There is currently no way to measure fundamental figures of merit such as miss and false alarm rate" — no ground truth | inject the target: thousands of bugs, each with a triggering input |
| **Fuzzing** (Magma 2021) | 118 reinserted real bugs across 7 programs, an oracle each; crash counts are "inaccurate due to imperfections in deduplication" | curated core + injected shell, every item machine-checkable |

The pattern: **each field fixed its metric by making ground truth machine-checkable, then discovered the old numbers were inflated.** Threat modelling is the last task in the family still scoring itself against a reference answer — and the TSE review shows the next step in that family's arc, which is not a better proxy but a *causal* comparison.

Two things this stream does not license: "LLM threat models are bad" (SecLLMHolmes is about vulnerability detection, a different task), and a null (§7).

---

## 6. Stream S5 — agreement is not independence

Threat models are corroborated socially: two reviewers, two tools or two models producing the same threat is read as evidence it is real.

**Kleinberg & Raghavan (PNAS 2021)** show formally that monocultural convergence on one algorithm across decision-makers *can reduce the aggregate quality of decisions even when the algorithm is more accurate for any one agent in isolation*. No shock or correlated failure is needed; the correlation itself does it. **Bommasani et al. (2022)** operationalise it as the *component-sharing hypothesis* — shared training data or a shared model produces more homogeneous outcomes — and confirm it on fairness benchmarks and on foundation-model sharing.

**The unbuilt link:** both papers are about decisions (who gets a loan, who gets hired). A threat model is a *claim set about a system*, not a decision about a person, and homogenisation of claims has a different consequence: it inflates the apparent weight of agreement, because reviewers treat concurrence as independent confirmation. Nobody has measured that in threat modelling. Cheapest form: three model families, one corpus, Krippendorff's α between models vs each model's agreement with planted grounding.

With the FGCS benchmark now reporting low similarity to expert baselines, this becomes more than a curiosity: if all six tools disagree with experts *in the same direction*, then "no tool found it" is one failure, not six.

---

## 7. Stream S6 — the statistics the field is missing

**Risk–coverage (Geifman & El-Yaniv 2017).** Fix an acceptable error rate, let the classifier reject, and measure the coverage retained. For us: fix an acceptable false-threat rate, then ask how many real threats each method still finds. This is the matched-rate table, and it appears nowhere in the 15 supplied papers.

**Calibration (Guo et al. 2017).** Modern nets are miscalibrated; temperature scaling is cheap. For us: a threat with a confidence score can be thresholded only if the scores mean something; measuring ECE on threat-level confidence turns "9 threats" into "9 threats, of which 0.4 survive calibration".

Neither is about security. Both are load-bearing, which is why they are admitted despite predating the window.

---

## 8. Stream S7 — this is now a compliance question

- **NIST SP 800-53 Rev. 5** (given) is the audited control catalogue, available as machine-readable OSCAL.
- **COSAiS / NISTIR 8605 + 8605A** (annotated outline, January 2026) tailors SP 800-53 into an AI overlay, mapping to design-and-architecture controls (e.g. the SA-17 family). It does not specify how a design-level threat analysis is to be *validated*; it inherits the assumption that one was done well. **[verify: the phrase "threat model" does not appear in the January 2026 outline — do not claim it mandates threat modelling.]**
- **NIST AI 100-2e2025** supplies the adversarial-ML taxonomy.
- **EU CRA (Regulation 2024/2847)** makes risk assessment an obligation for products with digital elements.
- **UNECE R155 + ISO/SAE 21434** make threat analysis and risk assessment a precondition for vehicle type approval.

The stake sentence: *a threat model is now an input to a compliance decision, and the field that produces it has published that it cannot show it improves security.*

---

## 9. The assumption ledger

Seven assumptions carry the field. Each is testable. None has been tested in threat modelling. *(A8 and A9 are new in v2; A1–A3 are sharpened by the FGCS caveat.)*

| # | Assumption | Who relies on it | What breaks it | Tested? |
|---|---|---|---|---|
| **A1** | An expert-written threat list is a valid ground truth for a system | all 8 LLM-TM studies; FGCS's four baselines; STRIDE GPT; the 5G pair | only 16% of studies used an external pre-registered ground truth (SoK); two experts produce different lists | No |
| **A2** | Disagreement with the reference = false positive | every precision/recall study, FGCS included | a threat absent from the list may be real; a threat on the list may be impossible here | No |
| **A3** | More threats found = more analysis done | count-based metrics; FGCS names the pathology ("fewer threats … more likely to have a better result") | a tool can emit 30 plausible threats for a 3-component system | Named, not measured |
| **A4** | Two models (or reviewers) agreeing corroborates a threat | practitioner workflow; multi-agent role designs (PILLAR) | shared priors: Kleinberg 2021, Bommasani 2022 | Not for threat models |
| **A5** | A threat that cannot be executed is still worth reporting | the practitioner literature | it inflates perceived coverage and dilutes triage | No |
| **A6** | The tool's input is trustworthy | Threagile consumes YAML; ASTRIDE diagrams; PILLAR prose | the input is often written by the assessed party or a third party (SBOM, IaC, vendor doc) | No |
| **A7** | Similarity to a reference threat ≈ correctness | Jaccard/cosine/sentence encoders, per the SoK inventory and FGCS | paraphrases score high; wrong mechanisms score high; monotone in verbosity | Threshold sensitivity studied (FGCS), validity not |
| **A8** | **Elicitation quality predicts security outcome** | the entire field, implicitly: every paper optimises the proxy | if a low-F1 threat model still prevents defects, or a high-F1 one does not, the proxy is unvalidated | **No — TSE Finding 1: zero causal studies in 109 sources** |
| **A9** | **Threat models change what gets built** | the business case for every tool and for the practice itself | implementers may ignore them, or comply superficially | **No** |

**Which assumption is the paper?** A8 and A9 are one assumption — the proxy's validity — and it is the only one whose absence the field has published about itself. A1–A3 are the measuring-instrument critique; A4 is the corroboration critique; the rest are boundary conditions.

---

## 10. Gap catalogue, scored

Weights: checkability ×2, surprise ×2, cheapness ×1, control-ability ×2, headroom ×1, brief-alignment ×1 (max 50). Scores are my judgement **[inference]**.

| # | Candidate gap | Species | Score | Verdict |
|---|---|---|---|---|
| **G-G** | **The unrun experiment.** Does a threat model change the security of what gets built? Paired: same design and same implementer, with and without a threat model; outcome = violated security invariants in the produced code. | **G2 missing axis** (the outcome axis) + G4 | **45** (5,5,4,5,5,5) | **build this** |
| **G-A** | **The patched twin.** Give a modeller a system with no planted flaw (the patched twin of one that has one) and count what it invents. Every published tool's false-threat rate is unknown. | G1 broken incumbent | 43 (5,5,4,5,4,5) | build as contribution 1 + the negative control of G-G |
| **G-B** | **Consensus ≠ coverage.** α(model, model) ≫ α(model, truth) on the same corpus. | G1+G2 | 40 (5,5,3,4,5,4) | contribution 4, same runs |
| **G-D** | **Attacker-writable input.** Inject into the IaC/diagram/prose the tool consumes; the threat model shifts and the auditor cannot tell. | G3 attacker-writable trust | 40 (5,5,4,5,3,3) | strong, different paper; 8–12 h |
| **G-F** | **Control grounding.** The recommended control is already deployed, or impossible in this stack. | G4 | 37 (5,4,4,4,4,3) | one extra column in G-G |
| **G-C** | **Reachability.** A threat counts only if an agent can walk the path. | G4 | 35 (4,4,2,4,4,5) | mechanism test for G-G, not a headline |
| **G-E** | **Method ranking flip.** STPA vs STRIDE vs LLM on the same systems across metrics. | G2 missing axis | 30 (4,3,3,3,3,4) | appendix |

**Why G-G wins.** It is the field's published missing experiment (TSE Finding 1), it has a within-system paired design (so n is cheap and the comparison is clean), it converts the field's proxy into a validated or invalidated quantity, and it makes every other result in the paper a *dose*: how much of the expert effect do the LLM tools deliver. G-A gives it the negative control and the honesty; G-B gives it the reason to care about correlated tools.

**What G-G is not.** It is not "LLMs are bad at threat modelling" (the FGCS paper already shows low elicitation performance; repeating that is L0). It is not "threat modelling doesn't work" (the TSE review explicitly refuses that inference). It is: *the with/without comparison, run once, in a controlled setting, with a machine-checkable outcome.*

---

## 11. The gap, in three paragraphs

**What the field does.** It generates threat models with LLMs and scores them by similarity to a human reference list. The 2026 state of the art is a well-built benchmark: 6 tools, 56 threat models, 4 human baselines, sentence-transformer mapping, and a finding of low relative performance with differences split evenly between prompting and model. Behind it, the 2026 synthesis of 29 empirical studies reports that only 16% used an external, pre-registered ground truth; beside it, the 2026 TSE review of 109 sources reports that **no study compares security with and without threat modelling in a specific case**.

**The number that would break the incumbent.** Take 24 designs, each with three hidden, machine-checkable security invariants. Six arms on the same implementer and the same token budget: design only; design + expert threat model; design + an LLM threat model from each of two model families; design + a length-matched generic checklist (placebo); design + the expert threat model with the invariant-relevant threats removed (ablation). Outcome: the fraction of invariants violated in the code that gets built, scored blind. If the expert threat model cuts violations by a quarter and the LLM one by nothing, the field's low-F1 finding is the least interesting thing about it. If both cut equally, the benchmark's F1 has no relation to benefit and the proxy is dead. **[target numbers, not results]**

**Why it is not already done.** Because the field's unit is the threat list, and a list is cheap to score and cheap to publish; the with/without comparison needs an implementer, a hidden test suite, and the willingness to measure security rather than text. That is exactly the move the adjacent literatures made when their proxies ran out: LAVA and Magma injected ground truth, SecLLMHolmes added the patched control, PrimeVul stopped leaking labels. The TSE review has already written the call; nobody has answered it.

---

## 12. Novelty algebra, filled

> **S1 (concede).** Threat models are elicited by LLMs and benchmarked against human baselines, most recently across 6 tools and 56 threat models with sentence-transformer mapping [FGCS 2026], and the field's evaluation practice is audited as relying on external pre-registered ground truth in 16% of studies [SoK 2026]. The practice itself has no causal evidence in 109 sources [TSE 2026]. Injecting known faults and using patched counterparts are LAVA's and SecLLMHolmes' devices, and correlated decisions are Kleinberg & Raghavan's theory.
>
> **S2 (delta).** What is new is that the unit of evaluation moves from the threat list to the **built system**: the same design and the same implementer are run with and without a threat model, and the outcome is a machine-checkable invariant violation rate. This makes the field's proxy falsifiable for the first time — an F1 score can be high while the benefit is zero, and that is now a measurable claim rather than an open question. Neither the FGCS benchmark nor the TSE review reports such a comparison, and no study in either corpus uses a placebo threat model to separate "specific threat knowledge" from "extra security text".

| Slot | Answer |
|---|---|
| Method that is old | fault injection (LAVA 2016; Magma 2021); patched-control scoring (SecLLMHolmes 2023) |
| Theory that is old | risk–coverage (Geifman 2017); calibration (Guo 2017); monoculture (Kleinberg 2021; Bommasani 2022) |
| **The one clause that is new** | **the outcome is the security of the artifact that gets built, under a paired with/without threat-model manipulation with a placebo arm** |
| Property that follows | the threat list becomes a validated or invalidated *proxy*, and its F1 becomes a dose rather than a score |
| Rival that lacks it (1) | FGCS 2026 benchmark (6 tools, 56 models): measures similarity to human baselines, not effect on the artifact |
| Rival that lacks it (2) | the 8 LLM elicitation studies + ThreMoLIA's measurement framework: all score the list |
| Rival that lacks it (3) | TSE 2026 review: names the missing comparison; does not run it |
| Rival that lacks it (4) | Bakka et al. 2026 selection framework: scores tool output and governance risk, not the security of the built artifact |

---

## 13. Claim lattice and the minimum publishable experiment

*Operationalised in `RESEARCH_GAP.md` — six arms, invariant archetypes, the functional gate, measured unit economics, and the go/no-go gates.*

| Slot | Sentence | Evidence | Section |
|---|---|---|---|
| **C1 measure** | "The 2026 state of the art scores threat models by similarity to human baselines; on the field's own audit, 16% of 29 empirical studies used an external pre-registered ground truth, and no study among the 109 sources of the field's effectiveness review compares security with and without threat modelling." | SoK; TSE | 2.2, 2.4 |
| **C2 propose** | "We run the with/without comparison: paired designs, one implementer, five conditions, outcome = violated machine-checked security invariants." | Fig. 1, Alg. 1 | 3 |
| **C3 show** | "The expert threat model cut invariant violations from a% to b% (Δ, 95% CI); the best LLM threat model from a% to c%; the placebo checklist moved nothing; and a threat model's F1 against the expert list did not predict its effect." | paired table + regression | 5.2–5.3 |
| **C4 map** | "The effect appears only when the threat model names the mechanism (dose–response); threats with no code artifact produce no measurable change; and an implementer that has read the paper's own test suite shows the ceiling of the manipulable effect." | dose–response; escape cases | 5.4 |

### 13.1 The four cells

| Cell | Design | n | Metric |
|---|---|---|---|
| **H** honest / null | design only (C0) and generic-checklist placebo (C4) | 24 systems × 2 | invariant violation rate |
| **P** positive | design + expert threat model (C1) | 40 | violation rate; the effect to be replicated |
| **B** baseline | design + LLM threat model, two model families (C2, C3) | 24 × 2 | violation rate; dose of the expert effect |
| **S** stress / ablation | expert threat model with the invariant-relevant threats removed (C5) | 40 | dose–response slope; the mechanism test |

Total: **24 designs × 6 conditions = 144 implementations.** A feasibility probe measured 25 s mean per implementation (range 4.6–73.6 s), so compute is **1.0–2.9 h**, not the critical path. Authoring the units measured 20–30 min per design unscaffolded, which is why n fell from 40 in v2 to 24 in v3: the constraint is authoring, not running. Full arithmetic in `RESEARCH_GAP.md` §4.2.

### 13.2 What each control rules out

| Control | Rules out |
|---|---|
| placebo checklist identical in length | "any extra security text helps" |
| ablation removing the relevant threats | "the threat model's *content* did not matter, only its presence" |
| two model families for the implementer | "the effect is one model's quirk" |
| blind scoring by a script, tests unseen by the implementer | scoring bias and test leakage |
| reference solution passes all invariants | an unsatisfiable test suite |
| same design, same seed, same token budget | budget and prompt-length confounds |

### 13.3 Falsifier, written before the data

> This project fails if the expert threat model does not reduce invariant violations relative to design-only, i.e. if the with/without difference is indistinguishable from zero at n=24. In that case the answer to the field's open question is "no measurable effect in this setting", which is still a publishable finding — the first causal estimate, and a negative one — but the paper's claim becomes a bound, not a benefit.

### 13.4 Figures

**F1** the loop on one design (design → five conditions → implementer → hidden invariants → blind score), with real values. **F2** paired dot plot: per design, violations under each condition, lines joining the same design. **F3** dose–response: probability that invariant *i* is violated, against whether the threat model named *i*. **F4** proxy validity: each method's F1 against the expert list on the x-axis, its measured benefit on the y-axis — the figure that decides whether the field's metric means anything.

---

## 14. What this method will not see

1. **The implementer is an LLM, not a team.** A coding agent reads the threat model; a human team argues about it, ignores it, or uses it politically. The effect measured is an upper bound on machine attention, not on organisational adoption.
2. **Our invariants are ours.** They are hidden, machine-checkable talent: that makes them blind-scorable and unrepresentative. Threats with no code artifact — process, physical, supply-chain — are invisible by construction.
3. **Leakage through specificity.** If the expert threat model names the invariant, the implementer fixes it trivially. That is *why* the dose–response (F3) is the mechanism test and why the ablation (C5) exists; if the effect vanishes when the relevant threats are removed, the effect is content, not presence.
4. **Scale.** Forty small modules is not a system. The paper must say "modules", not "applications", and generalise only to the class of designs that fit a spec.
5. **Generality across tools.** Six conditions, two implementer families, one threat-model generator family. A claim about "LLM threat models" from one generator would be an overclaim; report it as one generator, named and versioned.
6. **The field's own caveat applies to us too.** A method that produces fewer, better threats may look better on our metric for the wrong reason. Fix the number of threats per condition, or report the metric as violations per invariant, which is insensitive to list length.

---

## 15. Reference budget

**Target 16–18 references.** All verified.

*Ancestry (4):* Shostack 2014 · Xiong & Lagerström 2019 (`10.1016/j.cose.2019.03.010`) · Granata & Rak 2023 (`10.1007/s11219-023-09634-4`) · Van Landuyt SoK 2026 (`10.1016/j.cose.2026.105179`)

*The two papers the project answers (2):* **Tran et al., IEEE TSE 52(4) 2026, 1352–1370**, `10.1109/TSE.2026.3662996` (no causal evidence; future directions 4 and 5) · **Van Landuyt et al., FGCS 177 (2026) 108243**, `10.1016/j.future.2025.108243` (56 threat models, 6 tools, low expert-level performance)

*The evaluation-framework rival (1):* Bakka et al. 2026, SECRYPT 689–700, `10.5220/0015000400004103`

*Method import (3):* LAVA (`10.1109/SP.2016.15`) · Magma (`10.1145/3543516.3456276`) · SecLLMHolmes (`arXiv:2312.12575`)

*Statistics (3):* Geifman & El-Yaniv (`arXiv:1705.08500`) · Guo et al. (`arXiv:1706.04599`) · PrimeVul (`arXiv:2403.18624`, for the overestimation precedent)

*Theory (2):* Kleinberg & Raghavan (`10.1073/pnas.2018340118`) · Bommasani et al. (`arXiv:2211.13972`)

*Tools you run, cited in setup (2–3):* the threat-model generator you use (e.g. `arXiv:2512.04785` ASTRIDE, or `10.1109/eurospw67616.2025.00038` PILLAR) + Threagile/STRIDE GPT as the method baseline

*Stake (1):* NIST SP 800-53 Rev. 5, or the COSAiS draft — one only

**Drop:** the SL5 trio (unverifiable) · one of the two 5G papers (same task) · the four tool/repo entries as *citations* (cite them where you run them) · CTIBench/SEVEN-LLM/CTINexus unless the pipeline is in the paper.

---

## 16. Verification status

Full log: **`VERIFICATION_LOG.md`** (run 2026-11-27). Summary:

| Class | Checked | Verified | Unresolvable |
|---|---|---|---|
| arXiv IDs | 22 | 22 | 0 |
| DOIs | 21 | 21 | 0 |
| Supplied PDFs | 15 | 15 | 0 |
| Given list (unique) | 22 | 19 | 3 (SL5 trio) |
| Standards / regulation | 6 | 4 (+2 bot-blocked, open in browser) | 0 |
| Secondary citations reached via a survey | 6 | 0 | **do not cite directly** |

**Still open, and material:**

| Item | Status |
|---|---|
| FGCS 2026 supplementary materials (per-metric tables, hallucination analysis) | cited there as `[17]`; not in the folder. Read before trying to beat their numbers |
| FGCS per-tool F1 values | in their Table 4/5; quote one if you reference their result |
| Kwarteng et al. 2025 numbers | paper verified, **numbers unread** — it is the human baseline |
| Six SoK-cited LLM-TM studies (Gadyatskaya & Papuc 2023; Yang 2024; Jeršič 2025; Buseth 2026; +2) | no independent record found. Cite **through the SoK**, never directly |
| COSAiS "threat model" wording | absent from the January 2026 outline; do not claim it mandates threat modelling |
| ISO/SAE 21434 and UNECE R155 pages | HTTP 403 to scripted access; open in a browser before citing |
| Whether G-G is already running | as of 2026-11-27, a Crossref search for a with/without controlled experiment returns nothing on-point. Re-check before committing 8 hours |
| Bakka et al. 2026 full text | abstract only; read the metrics before claiming our framework supersedes theirs |

---

## 17. Reading order (2.5 hours)

Tran et al. §RQ1 / Finding 1 + §VI-F future directions (30 min) → FGCS 2026 §5 results + §6.1 threats to validity (45 min) → Bakka et al. metrics section (20 min) → Van Landuyt SoK §4 + Table 5 (25 min) → Kwarteng user study, results only (20 min) → SecLLMHolmes FPR section (15 min) → LAVA §I + §VI (20 min).

The first three tell you what the field has declared missing, what the ceiling looks like, and what the closest framework already claims. The fourth tells you how weak the ground truth is. The last three tell you the method is sound.

---

## 18. Fit to the official Sprint requirements

Read from `Guidelines.md` after §1–17 were drafted. Four constraints bind the paper that comes out of this review.

| Requirement | Status for this project | Action |
|---|---|---|
| **Theory of change, first paragraph** (how the result helps defend frontier AI infrastructure) | missing from the review; the gap is a measurement claim, not yet a defence claim | write it as: **if** threat models are scored against the artifact that gets built, **then** an assurance reviewer or platform security lead can reject a threat list that never changed a design decision, **which changes** the risk that a shipped system inherits an undetected design flaw |
| **8 pages max**, excluding references and appendices | the review's apparatus is already 5× a paper body | body 4 sections: gap (1) · method (1.5) · results (2) · discussion+limits (1); everything else to appendix |
| **Abstract 150–250 words** | consistent with the skill's 150–250 target | one number from C1, one from C3, one admitted limit |
| **Limitations and Dual-Use appendix** (required) | §14 supplies the five limits; dual-use is easy here | state: this measures defences; it does not produce an offensive capability; the corpus is public designs |
| **Ground rules:** public data only · defence/methodology framing · publicly attributed adversaries | **satisfied by construction** — generated designs, public models, no live target | say so in one sentence in the appendix; do not assume the judge infers it |

**The rubric is 3 dimensions × 1–5** (Impact Potential & Innovation · Execution Quality · Presentation & Clarity). **Dimension 1 is the binding constraint.** It asks whether the work is "actually new to the field, or replicating recent work". Two 2026 papers already: built the comparative benchmark (FGCS: 6 tools, 56 models) and proposed an evaluation framework (Bakka et al., SECRYPT 2026). A submission that scores threat lists again scores 2 on Innovation however clean the execution. The with/without experiment is the only item in this review that no 2026 paper claims, and it is claimed by the field's own TSE review as missing.

---

*All identifiers in this document resolve as of 2026-11-27; see `VERIFICATION_LOG.md` §2–§7. Numbers marked **[target]** are experiments to run, not results.*
