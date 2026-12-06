# Reference plan v2 — Threat Modelling (Track 2)

**Supersedes v1 (2026-11-27, morning).** v1 recommended a benchmark + twin-system probe. Two 2026 papers, since read in full, changed that: the field has no causal evidence at all (IEEE TSE 2026, 109 sources) and the benchmark lane is occupied (FGCS 2026, 6 tools / 56 threat models). The project is now the **with/without experiment**. See `LITERATURE_REVIEW.md` v3 §11–13 for the argument; this file is only the reference logistics.

**Verification:** 22 arXiv IDs and 21 DOIs resolved on 2026-11-27. Full log in `VERIFICATION_LOG.md`. Nothing below is cited that was not opened.

---

## 1. What the given list is, measured

| Property | Given list | Needed by the skill's §3.2 / §2.16 |
|---|---|---|
| Unique entries | 22 (the `.rtf` repeats the list twice → 44 lines) | — |
| Method ancestry | 9 (STRIDE, attack trees, Threagile, STPA/STPA-Sec ×4, SL5 ×3) | yes, have it |
| Papers with a number you can beat | 2, and they are the **same 5G STRIDE-sorting task** | 1 suffices |
| Detection/measurement statistics (FPR, intervals, agreement, calibration) | **0** | ≥ 2 |
| A rival named as *lacking a property* | **0** | ≥ 2 |
| An external instrument (law, regulator, standard with teeth) | **0** | 1 |
| Non-paper entries (tool, repo, values doc) | 4 | context only, never evidence |
| Unresolvable in arXiv/Crossref/web | **3** (the SL5 trio) | verify or drop |
| Missing although it is STRIDE's origin | Shostack 2014 | yes |
| Missing taxonomies | CAPEC, ATT&CK (only ATLAS is given) | yes |

The list answers "what is threat modelling?". None of it answers "what would count as a threat model being wrong?" — so the novelty algebra has parents to concede and no rival to beat.

---

## 2. The project the references must serve

**Claim** (full spec: `RESEARCH_GAP.md`). The field scores threat models by similarity to a human reference list. Nobody has measured whether a threat model changes the security of the artifact that gets built. We run that comparison: 24 designs × 6 arms (design only · expert threat model · LLM threat model from two model families · length-matched placebo checklist · ablated expert threat model), one fixed implementer, outcome = violated hidden machine-checked security invariants. Blind-scored, paired within design.

**The number to produce [target].** "The expert threat model cut invariant violations from a% to b% (Δ, 95% CI); the best LLM threat model delivered c% of that effect; the placebo checklist moved nothing; and a threat model's F1 against the expert list did not predict its effect."

**Falsifier.** If expert-TM does not beat design-only at n=24, the paper becomes the first causal *negative* estimate — still the answer to TSE's Finding 1, but a bound rather than a benefit.

**Budget fit (`Guidelines.md`).** 8 pages excluding references and appendices; abstract 150–250 words; **theory-of-change paragraph required before the introduction** (fill `DOSSIER_TEMPLATE.md` §0b first — the reference pack does not supply it); "Limitations and Dual-Use / Ethical Considerations" appendix required. 18 references are comfortable at that length — references do not count toward the 8 pages, so the constraint is *how many you can discuss in the body*, not how many you can list. Plan on 8 discussed, 10 listed.

---

## 3. The reference pack, by role (18 entries)

### A. Ancestry to concede — "this is old"

| # | Reference | ID | Verified | What it buys |
|---|---|---|---|---|
| A1 | Shostack, *Threat Modeling: Designing for Security*, Wiley 2014 | ISBN 978-1118809990 | book (Wiley) | STRIDE's origin; else you cite a tool as the ancestor of a method |
| A2 | Xiong & Lagerström, SLR, *Computers & Security* 84 (2019) | `10.1016/j.cose.2019.03.010` | ✓ | the method class, 54 publications |
| A3 | Granata & Rak, *Software Quality J.* (2023) | `10.1007/s11219-023-09634-4` | ✓ | 55 studies, 4 open-source tools compared |
| A4 | Van Landuyt et al., SoK quality model, *C&S* 172 (2026/27) | `10.1016/j.cose.2026.105179` | ✓ | 29 studies; 48% / 28% / **16%** ground-truth audit |

### B. The two papers the project answers

| # | Reference | ID | Verified | What it buys |
|---|---|---|---|---|
| B1 | **Tran, Verreydt, Yskout & Joosen**, *IEEE TSE* 52(4) 2026, 1352–1370 | `10.1109/TSE.2026.3662996` | ✓ | **Finding 1: no causal evidence in 109 sources.** Future directions 4 and 5 are the brief |
| B2 | **Van Landuyt et al.**, *FGCS* 177 (2026) 108243 | `10.1016/j.future.2025.108243` | ✓ | the ceiling: 6 tools, 56 threat models, low expert-level performance, FP = disagreement not falsity |

### C. Rivals that lack the property

| # | Reference | ID | Verified | What it lacks |
|---|---|---|---|---|
| C1 | Bakka et al., SECRYPT 2026, 689–700 | `10.5220/0015000400004103` | ✓ (DOI + abstract) | a selection framework: scores tool output and governance risk, not the built artifact |
| C2 | ThreMoLIA, ESEM 2025 | `10.1109/esem64174.2025.00068` | ✓ | measurement framework + benchmark, "partly validated"; no rate |
| C3 | PILLAR, EuroS&PW 2025 | `10.1109/eurospw67616.2025.00038` | ✓ | end-to-end LINDDUN automation; a worked application, not a rate |
| C4 | AbdulGhaffar & Matrawy 2025 · Pourhanifeh et al. 2026 (one combined entry) | `arXiv:2505.04101` · `arXiv:2605.10808` | ✓ | the field's only quantitative comparison is a labelling subtask, twice |
| C5 | ASTRIDE (if you run it) | `arXiv:2512.04785` | ✓ | generation from diagrams; no effect measured |
| C6 | Naqvi et al. 2026 (near-miss controlled experiment on generated code) | `10.2139/ssrn.6731323` | ✓ | manipulates model/prompt style, not threat-model presence |
| C7 | Aydın et al. 2025 (AI-generated JS is insecure) | `10.1109/csr64739.2025.11130176` | ✓ | supplies arm A's prior, not an intervention |

### D. Method import — the reason the design is not arbitrary

| # | Reference | ID | Verified | Buys |
|---|---|---|---|---|
| D1 | LAVA, IEEE S&P 2016 | `10.1109/SP.2016.15` | ✓ | injected ground truth; miss *and* false-alarm rates |
| D2 | Magma, SIGMETRICS 2021 | `10.1145/3543516.3456276` | ✓ | 118 reinserted bugs + oracles; why crash counts fail |
| D3 | SecLLMHolmes 2023 | `arXiv:2312.12575` | ✓ | **the patched control**; high FPR; 26%/17% flip on renaming |

### E. Statistics and theory

| # | Reference | ID | Verified | Buys |
|---|---|---|---|---|
| E1 | Geifman & El-Yaniv 2017 | `arXiv:1705.08500` | ✓ | risk–coverage = the matched-rate comparison |
| E2 | Guo et al. 2017 | `arXiv:1706.04599` | ✓ | calibration; why "N threats" needs a threshold |
| E3 | PrimeVul 2024 | `arXiv:2403.18624` | ✓ | 68.26 → **3.09** F1 when the benchmark stops leaking |
| E4 | Kleinberg & Raghavan, PNAS 2021 | `10.1073/pnas.2018340118` | ✓ | monoculture lowers aggregate quality |
| E5 | Bommasani et al. 2022 | `arXiv:2211.13972` | ✓ | component-sharing ⇒ homogenization |

### F. Stake — one only

| # | Reference | ID | Verified |
|---|---|---|---|
| F1 | NIST SP 800-53 Rev. 5 (+ COSAiS/NISTIR 8605c draft if you discuss AI overlays) | `csrc.nist.gov` (HTTP 200) · `10.6028/nist.ir.8605c` | ✓ |

**Total: 18** (A4 + B2 + C5 + D3 + E5 + F1). If space forces 16, cut C5 and one of E2/E3.

---

## 4. If you add only six

1. **TSE 2026 (B1)** — the gap statement, in the field's own words, from its flagship venue.
2. **FGCS 2026 (B2)** — the ceiling you are building on, and the FP definition you must distinguish from falsity.
3. **Van Landuyt SoK 2026 (A4)** — the 16% number that makes the ground-truth critique quantitative.
4. **Bakka 2026 (C1)** — the closest evaluation framework; cite it or be accused of not knowing it.
5. **SecLLMHolmes (D3) + LAVA (D1)** — the patched control and the injected ground truth; the method's lineage.
6. **Kleinberg & Raghavan (E4)** — the theory that turns "models agree" into "shared priors".

---

## 5. Kill list

| Item | Reason |
|---|---|
| The SL5 trio (Thiergart et al. 2026) | unresolvable in arXiv, Crossref and web search; three of 22 given entries rest on it. Use at most as "the partner standard", with no page claims |
| One of the two 5G STRIDE papers | same task, same domain; keeping both reads as padding |
| Threat Modeling Manifesto, STRIDE GPT, Threagile, MITRE ATLAS as *citations* | tools and values documents; cite where you run them |
| Six SoK-cited LLM-TM studies (Gadyatskaya & Papuc 2023; Yang 2024; Jeršič 2025; Buseth 2026; +2) | no independent record found; cite **through the SoK**: "as surveyed by Van Landuyt et al. (2026)" |
| CTIBench / SEVEN-LLM / CTINexus | only if the CTI pipeline is in the paper; otherwise a category error (§4 of the review) |
| Greshake / AgentDojo / InjecAgent | only if you take the injection pivot |
| "novel" | 0 occurrences in the corpus's best paper |

---

## 5b. Fit to the official rubric

| Official dimension | What this pack does for it |
|---|---|
| **Impact Potential & Innovation** | A1–A4 concede the method; B1–B2 establish that the field has published the missing comparison; C1–C5 name the rivals and the delta against each; §3's clause is the only unclaimed item |
| **Execution Quality** | D1–D3 supply the injected ground truth and the patched control; E1–E5 supply the statistics and the theory; the four-cell MPE is in the review §13 |
| **Presentation & Clarity** | 18 references, 8 discussed; one figure can carry the whole argument (F4: F1 against benefit) |

Dimension 1's wording — "actually new to the field, or replicating recent work" — is why C1 (Bakka) and B2 (FGCS) are load-bearing rather than polite. Without them the submission looks like a re-run of 2026 work in a smaller setting.

---

## 6. Log — what this pass changed

| Date | Change | Driver |
|---|---|---|
| 2026-11-27 (v1) | first pack: ancestry + rivals + method import, aimed at a twin/benchmark project | 13 PDFs + given list |
| 2026-11-27 (v2) | **project changed** from benchmark to causal with/without experiment | TSE Finding 1; FGCS occupying the benchmark lane |
| 2026-11-27 (v2.1) | **added Bakka 2026**; TSE DOI resolved; 6 SoK-only citations downgraded | verification sweep (`VERIFICATION_LOG.md` §6) |
| — | `10.1109/SP.2016.42` (v1's LAVA guess) | **wrong DOI**, removed; LAVA is `10.1109/SP.2016.15` |
| — | Three SL5 entries | logged unresolvable, still in the given list |

---

## 7. Standing rule adopted

> Cite only what you have opened. Anything reached through a survey is attributed to the survey.

Applied at submission: 43 of 45 identifiers resolved; 2 standards pages bot-blocked; 3 given entries unresolvable; 6 secondary citations survey-attributed. See `VERIFICATION_LOG.md` §8.
