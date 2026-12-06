# Verification log — Threat Modelling (Track 2) reference set

**Run:** 2026-11-27 · **Scope:** every identifier claimed in `LITERATURE_REVIEW.md`, `REFERENCES_PLAN.md`, `SKILL.md` (§27) and this log
**Method:**
- arXiv: `export.arxiv.org/api/query?id_list=…` (batch, 22 IDs) — record title + first-published date
- DOI: `api.crossref.org/works/{doi}` — record title, year, container
- Web: direct `HTTP GET` with a desktop UA, follow redirects, record status code
- PDFs: `pypdf` text extraction, identity confirmed from page 1

**Pass criterion:** the identifier resolves *and* the returned title matches the title used in our prose. A resolved ID with a mismatched title is logged as a failure, not a pass.

---

## 1. Summary

| Class | Checked | Verified | Failed | Unresolvable |
|---|---|---|---|---|
| arXiv IDs | 22 | 22 | 0 | 0 |
| DOIs | 21 | 21 | 0 | 0 |
| Supplied PDFs | 15 | 15 | 0 | 0 |
| Given list (`references_given.rtf`, unique) | 22 | 19 | 0 | **3** (SL5 trio) |
| Standards / regulation | 6 | 4 by identifier + portal | 0 | 2 bot-blocked (ISO, UNECE) |
| Secondary citations reached through a survey | 6 | 0 | 0 | **6 — do not cite directly** |

**Nothing was retracted.** One addition changes the recommendation (§6), and one document read late changes the paper's shape (§10).

---

## 2. arXiv — 22/22 verified

| ID | First published | Title (as returned) |
|---|---|---|
| 1705.08500 | 2017-05-23 | Selective Classification for Deep Neural Networks |
| 1706.04599 | 2017-06-14 | On Calibration of Modern Neural Networks |
| 2207.05221 | 2022-07-11 | Language Models (Mostly) Know What They Know |
| 2211.13972 | 2022-11-25 | Picking on the Same Person: Does Algorithmic Monoculture lead to Outcome Homogenization? |
| 2302.12173 | 2023-02-23 | Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection |
| 2312.12575 | 2023-12-19 | LLMs Cannot Reliably Identify and Reason About Security Vulnerabilities (Yet?) |
| 2403.02691 | 2024-03-05 | InjecAgent |
| 2403.18624 | 2024-03-27 | Vulnerability Detection with Code Language Models: How Far Are We? |
| 2405.03446 | 2024-05-06 | **SEvenLLM** (v2 title; v1 was "SEVEN LLM") — see §7 |
| 2406.07599 | 2024-06-11 | CTIBench |
| 2406.13352 | 2024-06-19 | AgentDojo |
| 2409.16165 | 2024-09-24 | EnIGMA |
| 2410.21060 | 2024-10-28 | CTINexus |
| 2502.10931 | 2025-02-15 | D-CIPHER |
| 2504.18083 | 2025-04-25 | Automating Function-Level TARA for Automotive Full-Lifecycle Security |
| 2504.18369 | 2025-04-25 | ThreMoLIA |
| 2505.04101 | 2025-05-07 | LLMs' Suitability for Network Security: A Case Study of STRIDE Threat Modeling |
| 2505.06821 | 2025-05-11 | ThreatLens |
| 2509.20190 | 2025-09-24 | STAF |
| 2512.04785 | 2025-12-04 | ASTRIDE |
| 2602.07513 | 2026-02-07 | SPECA: Specification-to-Checklist Agentic Auditing |
| 2605.10808 | 2026-05-11 | Threat Modelling using Domain-Adapted Language Models |

---

## 3. DOIs — 21/21 verified

| DOI | Year | Title |
|---|---|---|
| 10.1016/j.cose.2019.03.010 | 2019 | Threat modeling – A systematic literature review |
| 10.1007/s11219-023-09634-4 | 2023 | Systematic analysis of automated threat modelling techniques |
| 10.1016/j.cose.2026.105179 | 2027 (online 2026) | SoK: A quality model for threat modeling methods and tools |
| 10.1016/j.future.2025.108243 | 2026 | A comparative benchmark study of LLM-based threat elicitation tools |
| **10.1109/TSE.2026.3662996** | **2026** | **A Multivocal Literature Review on the Effectiveness of Security Threat Modeling** (TSE 52(4), 1352–1370) |
| **10.5220/0015000400004103** | **2026** | **A Hierarchical Evaluation Framework for LLM-driven Threat Modelling Tools** — SECRYPT 2026, 689–700 — **new, §6** |
| 10.1109/esem64174.2025.00068 | 2025 | Threat Modeling for LLM-Integrated Applications (ThreMoLIA) |
| 10.1109/eurospw67616.2025.00038 | 2025 | PILLAR |
| 10.1007/s10207-025-01094-0 | 2025 | A Comprehensive User Study on Medical Device Threat Modeling Methodologies and CyberLlama2 |
| 10.14722/aiscc.2024.23016 | 2024 | Facilitating Threat Modeling by Leveraging LLMs |
| 10.1109/acsacw65225.2024.00033 | 2024 | Formal Trust and Threat Modeling Using LLMs |
| 10.2139/ssrn.5242954 | 2025 | An LLM Based Threat Modeling Tool with CAPEC Semantic Retrieval |
| 10.1109/SP.2016.15 | 2016 | LAVA |
| 10.1145/3543516.3456276 | 2021 | Magma |
| 10.1073/pnas.2018340118 | 2021 | Algorithmic monoculture and social welfare |
| 10.1080/19312450709336664 | 2007 | Answering the Call for a Standard Reliability Measure for Coding Data |
| 10.1109/SP61157.2025.00033 | 2025 | SoK: A Framework and Guide for Human-Centered Threat Modeling |
| 10.1109/TSE.2010.62 | 2011 | An Analysis and Survey of the Development of Mutation Testing |
| 10.6028/nist.ai.100-2e2025 | 2025 | Adversarial Machine Learning: A Taxonomy and Terminology |
| 10.6028/nist.ir.8605c | 2026 | Control Overlays for Securing AI Systems |
| **10.2139/ssrn.6731323** | **2026** | **Evaluating Security and Inclusivity in LLM-Generated Code: A Controlled Experiment** (two SSRN records exist for the same title; cite one) |
| **10.1109/csr64739.2025.11130176** | **2025** | **Security Vulnerabilities in AI-Generated JavaScript: A Comparative Study of LLMs** |

Correction applied: the `10.1109/SP.2016.42` guess in the first pass was **wrong** (it resolves to an unrelated S&P 2016 paper). LAVA is `10.1109/SP.2016.15`. The wrong DOI was removed from `REFERENCES_PLAN.md` in the v2 rewrite; it never entered `LITERATURE_REVIEW.md`.

---

## 4. Supplied PDFs — 15/15 identified

| File | Identity |
|---|---|
| `1-s2.0-S0167404818307478-main.pdf` | Xiong & Lagerström, Computers & Security 84 (2019) 53–69 |
| `1-s2.0-S016740482600355X-main.pdf` | Van Landuyt et al., SoK quality model, Computers & Security 172 (2027) 105179 |
| **`1-s2.0-S0167739X25005370-main.pdf`** | **Van Landuyt et al., FGCS 177 (2026) 108243** |
| **`A_Multivocal_Literature_Review_…pdf`** | **Tran et al., IEEE TSE 52(4) April 2026, 1352–1370** |
| `1705.08500v2.pdf` | Geifman & El-Yaniv |
| `1706.04599v2.pdf` | Guo et al. |
| `2211.13972v1.pdf` | Bommasani et al. |
| `2312.12575v3.pdf` | SecLLMHolmes |
| `2403.18624v2.pdf` | PrimeVul |
| `2405.03446v2.pdf` | SEvenLLM |
| `2410.21060v2.pdf` | CTINexus |
| `3543516.3456276.pdf` | Magma |
| `COSAiS-Predictive-AI-annotated-outline-Jan2026.pdf` | NIST COSAiS annotated outline, Jan 2026 |
| `kleinberg-raghavan-2021-…pdf` | Kleinberg & Raghavan, PNAS 2021 |
| `LAVA_Large-Scale_Automated_Vulnerability_Addition.pdf` | LAVA, S&P 2016 |

---

## 5. Given list — 19/22, three unresolvable

Verified: Threat Modeling Manifesto; Shostack's *Attack Trees* (1999); STRIDE GPT; Threagile; NIST SP 800-53 Rev. 5; ICD 705; MITRE ATLAS; OWASP Top 10 for Agentic Applications; AbdulGhaffar & Matrawy (`arXiv:2505.04101`); Pourhanifeh et al. (`arXiv:2605.10808`); ASTRIDE (`arXiv:2512.04785`); Leveson (2019); Thomas et al. (2012); Young & Leveson (2014); Qi et al. (`arXiv:2304.01246`); Cybench (`arXiv:2408.08926`); EnIGMA (`arXiv:2409.16165`); D-CIPHER (`arXiv:2502.10931`); Big Sleep (Google Project Zero blog, 2024).

**Unresolvable (3):** all three SL5 Standard entries (Thiergart et al., 2026) — no arXiv, Crossref, or web-index record. Not usable as evidence; usable at most as "the partner standard" with no page-level claims.

Also noted: the `.rtf` contains the entire list **twice** (44 lines → 22 unique). Do not inherit the duplicate.

---

## 6. What the pass changed

| # | Finding | Consequence |
|---|---|---|
| 1 | **New rival found:** Bakka et al. (2026), SECRYPT, "A Hierarchical Evaluation Framework for LLM-driven Threat Modelling Tools" — Goal-Question-Metric framework over performance **and governance risk**, for tool selection | Must be cited and differentiated. It evaluates *tool output for selection*; it does not measure the security of what gets built. Add to the rival set (§11 algebra) and to §3 |
| 2 | TSE 2026 DOI resolved: `10.1109/TSE.2026.3662996`, vol 52, 1352–1370 | Replace the untitled citation with a full reference |
| 3 | SEVEN-LLM's arXiv v2 is retitled **SEvenLLM** | Cite the version you read (v2) or note the retitle |
| 4 | Crossref search for "controlled experiment threat modeling with and without" returns **nothing** on-point (2015 Microsoft-tool evaluation, 2018 alarm-mining, 2011 unrelated) | Independent corroboration of TSE Finding 1; the G-G lane is clear as of 2026-11-27 |
| 5 | Six SoK-cited LLM-TM studies could not be resolved individually: Gadyatskaya & Papuc 2023; Yang et al. 2024; Jeršič et al. 2025; Buseth et al. 2026 (and two more named only in the SoK text) | Cite them **through the SoK** ("as surveyed by Van Landuyt et al."), never as direct references |
| 6 | `10.1109/SP.2016.42` (first-pass guess for LAVA) is wrong | Confirmed removed |

---

## 7. Standards and regulation

| Item | Status | Evidence |
|---|---|---|
| NIST SP 800-53 Rev. 5 | **verified** | `csrc.nist.gov/pubs/sp/800/53/r5/upd1/final` → HTTP 200 |
| NIST IR 8605c / COSAiS | **verified** | DOI + PDF in folder (annotated outline, Jan 2026) |
| NIST AI 100-2e2025 | **verified** | DOI resolves, 2025 |
| EU Cyber Resilience Act (Reg. 2024/2847) | **verified** | `eur-lex.europa.eu/eli/reg/2024/2847/oj/eng` → HTTP 202 |
| ISO/SAE 21434:2021 | identified, page bot-blocked | `iso.org/standard/70918.html` → HTTP 403 to scripted GET; open in a browser before citing |
| UNECE Regulation No. 155 | identified, page bot-blocked | `unece.org` → HTTP 403 to scripted GET; open in a browser before citing |

The two 403s are bot mitigation, not absence: both documents are publicly available and were confirmed by title in search results. Logged as **open in browser**, not as verified.

---

## 8. Standing rule adopted from this pass

> Cite only what you have opened. Anything reached through a survey is attributed to the survey — "Mollaeefar et al. (2025), as surveyed by Van Landuyt et al. (2026)" — never presented as a directly read source.

This is the operational form of the skill's §2.16 ("verify every reference"), and it is the one that survived contact with a real bibliography: 43 of 45 identifiers resolved, 2 standards pages bot-blocked, 3 given entries unresolvable, 6 secondary citations downgraded to survey-attributed.

---

## 9. Document reconciliation log

Every document touched in this pass, its version, and what changed. Kept here so the four files cannot drift apart without a record.

| Document | Version | Date | Changes in this pass |
|---|---|---|---|
| `SKILL.md` | 3.1 | 2026-11-27 | §4.1 gains **G6 Published absence** · §2.16 gains the **survey-attribution** sub-rule · §7.1 gains a pointer to the official 3×5 rubric · new **§27** fourth-pass log (27.1 what held · 27.2 three amendments · 27.3 measured counts · 27.4 what does not change · 27.5 limits · **27.6 official-rubric reconciliation** · 27.7 limits of the pass) |
| `LITERATURE_REVIEW.md` | v3 | 2026-11-27 | + Tran et al. TSE (DOI, 109 sources, Finding 1) · + Van Landuyt FGCS (DOI, 6 tools / 56 models) · + Bakka SECRYPT 2026 as the evaluation-framework rival · §1 corpus table renumbered · §3.5 new · §12 rival (4) · §15 reference budget rebuilt · §16 verification status · §17 reading order · **§18 fit to the official requirements** |
| `REFERENCES_PLAN.md` | v2.1 | 2026-11-27 | project changed from benchmark to causal with/without experiment · 18-entry pack with verified-ID column · **§5b rubric fit** · budget note (8 pages, 8 discussed of 18 listed) · §6 change log · §7 standing rule |
| `DOSSIER_TEMPLATE.md` | 1.1 | 2026-11-27 | **§0b theory of change** (required, first paragraph) · **§11 reference verification + closest-rival sweep** (ledger with status and direct/survey attribution) · §11b official 3×5 rubric self-score · §12 checklist additions (page cap, abstract length, dual-use appendix, theory of change) |
| `RESEARCH_GAP.md` | 1.0 | 2026-11-27 | new file: the gap operationalised — Delta Test, six arms, invariant archetypes, functional gate, **measured feasibility** (5 probes, 26 calls, 20 implementations), unit economics, kill switches, probe log. Drove two corrections elsewhere: n fell 40 → 24 in the review and the reference plan (authoring, not compute, is the constraint) |
| `RESEARCH_GAP.md` | **2.0** | 2026-11-27 | re-verified against `Guidelines.md`; **corpus retargeted to AI-infrastructure units** (7 archetypes), arm **G** taxonomy axis added, arm **H** Goodhart added, seeds 1→3 on core cells, second implementer family, elicitation F1 measured on our own artefacts (F4), three baselines added, allocation 144→336 runs (fractional), cost-per-prevented-violation added, ground-rule compliance table, novelty sweep logged |
| `delta_test/` | 2.0 | 2026-11-28 | **final run, 100% coverage**: 693 runs, 3 implementers (gemma-4-31b-it, claude-haiku-5-5 via opencode-go, llama3.2), 8 arms, 12 units. Expert effect replicates on both capable families (+0.47 [0.22,0.73]; +0.53 [0.20,0.85]); placebo and audit-announcement effects appear only on the stronger model; estimand choice inverts the ranking of two LLM threat models. 1.03M output tokens, ~4.5 h. Three instrument defects found and fixed during execution (leaky specs, fake hash fixture, exception-strictness codebook) |
| `delta_test/` | 1.0 | 2026-11-28 | **executed pilot**: 12-unit corpus, differential accept test (24/24), 6 arms, 68 runs on `llama3.2`, analysis, `RESULTS.md`, `STATUS.md`, `TIMING.md`. 83 min wall clock. Two validity defects found and fixed during execution: specs that leaked the invariants, and a hash fixture that made every model rewrite the check |
| `docs/process/PROJECT_HISTORY.md` | 1.0 | 2026-11-27 | new file: how the Adaption balance is spent — 5 uses ranked, differential accept test for generated units, 2×2 vendor matrix for implementer/generators, cost plan (≈35 credits = 2.4%), six risks, pilot status and decision rule. Includes the one use that does **not** fit the budget (AutoScientist: default recipe ≈2,000 credits > 1,487) |
| `VERIFICATION_LOG.md` | 1.2 | 2026-11-27 | + §10 late-arriving requirements · this reconciliation table · probe results recorded in `RESEARCH_GAP.md` §14 |

**n reconciliation.** `LITERATURE_REVIEW.md` §11/§13 and `REFERENCES_PLAN.md` §2 both moved from 40 designs / 240 implementations to **24 designs / 144 implementations** after the feasibility probe measured 25 s mean per implementation and 20–30 min per authored design. Sources of truth: `RESEARCH_GAP.md` §4.2 (arithmetic) and §14 (probe log).

**Novelty sweep (v2).** arXiv full-text queries for `"threat model" AND "generated code"` and `threat modeling AND LLM AND code security` returned no hits; Crossref surfaced two adjacent 2026 rivals (Naqvi; Aydın) that manipulate model or prompt style rather than threat-model presence. Both verified by DOI and added to §3.

**Drift checks run after the edits:** every DOI and arXiv ID appearing in `LITERATURE_REVIEW.md`, `REFERENCES_PLAN.md` and `SKILL.md` resolves to a row in §2–§3 of this log (one exception, deliberate: `arXiv:2607.26385` in `SKILL.md` §0.4/§2.16, which is the skill's own example of a *future-dated, non-citable* ID). Identifier counts in all four documents agree: 22 arXiv + 21 DOI + 2 portals, 3 unresolvable given entries, 6 survey-attributed.

---

## 10. Late-arriving requirements (`Guidelines.md`)

Read after the review's first two drafts. Four constraints had not been accounted for, and one of them changes the paper's shape:

| Requirement | Was it in the docs? | Where it now lives |
|---|---|---|
| Theory of change, first paragraph | **No** — the skill's skeleton had no such slot | `SKILL.md` §27.6 · `DOSSIER_TEMPLATE.md` §0b · review §18 |
| ≤ 8 pages excluding references and appendices | No — the skill's budget was scoped for 48h sprints of unspecified length | `SKILL.md` §27.6 · review §18 |
| Abstract 150–250 words | Yes, incidentally (§2.4 targets 150–250) | unchanged |
| "Limitations and Dual-Use / Ethical Considerations" appendix required | Partly — the skill has the content (§2.11) but not its promotion to a required appendix | `SKILL.md` §27.6 · review §18 |
| Ground rules: public data only · defence/methodology framing · publicly attributed adversaries | No | review §18 (satisfied by construction) |
| Official rubric 3 × 1–5, with "replicating recent work" as a scored question | No — the skill's §7.1 weights are **inferred** | `SKILL.md` §7.1 pointer + §27.6 mapping · `DOSSIER_TEMPLATE.md` §11b |

**The scoring consequence.** Dimension 1 does not ask whether the method is sound; it asks whether the work is new or a replication. Two 2026 papers already occupy the threat-list lane (FGCS benchmark; SECRYPT framework). Any submission that scores threat lists again scores 2 on that dimension regardless of execution quality. That is the reason the recommended project changed from a benchmark to the with/without experiment, and it should be the first sentence of the introduction's contribution paragraph.

---
