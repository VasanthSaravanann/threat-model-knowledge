# Project dossier — fill this in the first 2 hours

Copy to `dossier.md` in the sprint repo, commit it before the first model call.
A dossier with empty slots is more useful than a plan with no slots: the empty cells name the experiments you are missing.

---

## 0. Brief decode

| # | The brief's question, verbatim | Its verb (detect / quantify / attribute / evaluate / recommend) | Does my project answer it? |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Track named (if the sprint has tracks): ______________________
Track focus sentence (one line, for §1.2 of the paper): ______________________

---

## 0b. Theory of change (required, first paragraph of the paper)

The sprint guidelines require this before the introduction. One paragraph, four parts:

**If** [my result] **then** [named defender: a platform team / an assurance auditor / a procurement reviewer] **can** [a specific decision they could not make before] **which changes** [the risk, for whom].

> Fill: If ______________________, then ______________________ can ______________________, which changes ______________________.

If this cannot be filled without the word "awareness", the project has no theory of change yet.

---

## 1. Asset sentence

> I can **[verb]** **[object]** on **[n]** **[units]**, because I have **[asset]**.

| Asset | Whose | Access (1–3) | Fresh (1–3) | Queryable (1–3) | What it unlocks |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

Does the asset predate the sprint? ☐ no ☐ yes → write the prior-work disclosure (§15.4).

---

## 2. The gap

**Species** (circle one): G1 broken incumbent · G2 missing axis · G3 attacker-writable trust · G4 unowned failure mode · G5 unbuilt instrument · G6 published absence (a review states the decisive study does not exist — quote it verbatim, then run it)

**The probe** (what I will run, in one sentence):

**The number that would embarrass the incumbent:**

**The falsifier** — this project fails if I observe:

Scored with §4.4 — checkability __ · surprise __ · cheapness __ · control-ability __ · headroom __ · brief-alignment __ → total __ / 50

---

## 3. Claim lattice

| Slot | My sentence | Its evidence | Section |
|---|---|---|---|
| **C1 Measure** — "the standard method flags _% of _." | | | 5.1 |
| **C2 Propose** — "we propose _, which _." | | | 3 |
| **C3 Show** — "on honest units _%, near the _% it was set to; on positive units _/_." | | | 5.2–5.3 |
| **C4 Map** — "_ escapes it, because _." | | | 5.4 |

Closure line for the contributions list: "These answer the brief's questions __ and __, on __ and on __."

---

## 4. Novelty algebra

- The method that is old: ______________________ [cite]
- The theory that is old: ______________________ [cite]
- **What is new, in one clause:** ______________________
- The property that follows: ______________________
- Rival A that lacks it: ______________________
- Rival B that lacks it: ______________________

Novelty type (circle): N1 new test · N2 new guarantee · N3 new mechanism of harm · N4 new axis · N5 automation of a manual step · N6 new asset · N7 new product category · N8 new policy instrument · N9 new causal handle

---

## 5. MPE — minimum publishable experiment

| Cell | Design | n | Metric | Threshold / decision rule | Status |
|---|---|---|---|---|---|
| **H** honest control | | | | near α = | |
| **P** positive control | | | | far from α | |
| **B** strongest baseline | | | | matched rate | |
| **S** stress / OOD | | | | | |

- Interval type: ☐ Wilson ☐ bootstrap ☐ exact binomial ☐ other ______
- Total budget: calls ______ · spend $______ · per-unit cost $______
- **Gate:** H and P both runnable today? ☐ yes ☐ no → narrow the claim to an existence proof

---

## 6. Evidence map (fill after results; delete any abstract clause with an empty row)

| Abstract clause | Number | Table / Figure | Section |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |

---

## 7. Conditions grid

| Condition | What it tests | Model | n | Expected | Actual |
|---|---|---|---|---|---|
| honest, same model | does the detector fire on nothing? | | | ~α | |
| honest, mixed models | does sharing a model explain it? | | | | |
| placebo / undelivered channel | does the *content* matter? | | | | |
| positive control | can it fire at all? | | | high | |
| stress / evasion | what does it cost to hide? | | | | |

---

## 8. What would kill this project

| Risk | Early signal | Mitigation | Decision point |
|---|---|---|---|
| the honest control fires as often as the positive | H ≈ P | change the metric, not the prose | hour 10 |
| no number for C1 | no result file by hour 12 | write the negative result honestly; keep the audit | hour 12 |
| the baseline beats me | matched-FPR table | report it; the comparison you lose buys trust | hour 20 |
| the artifact does not run | clean-clone fails | fix the repo, cut a figure | hour 42 |
| the brief asks a different question | re-read §0 | re-map the contributions to the brief's numbers | hour 6 |

---

## 9. Timeline and gates

| Hour | Gate | Pass? |
|---|---|---|
| 3 | asset sentence exists | ☐ |
| 6 | H and P designed | ☐ |
| 12 | a number exists for C1 | ☐ |
| 24 | evidence table has ≥ 4 rows | ☐ |
| 36 | ladder at rung 6+ | ☐ |
| 42 | clean clone reproduces the headline number | ☐ |

---

## 10. Appendix checklist

- [ ] A. What results establish / do not establish; dual use; cost and ethics; provider routing
- [ ] B. Every prompt, verbatim, for every role
- [ ] C. Every condition × every detector; calibration plots; labelled exploratory analyses; formulas or a falsifier
- [ ] D. Repo and data links; seed policy; pre-registration links; **deviation table**; prior-work disclosure
- [ ] E. LLM usage statement

---

## 11. Reference verification and rival sweep

Commit this before the first model call. Full protocol: `VERIFICATION_LOG.md`.

**Closest-rival sweep** (§27.2c). Search the last 12 months of the two venues your judge reads, using *their* words for your contribution — evaluation framework · quality model · benchmark · measurement study · audit — not yours. 30 minutes.

| Hit | Venue / year | Does it already claim my contribution? | What my delta is against it |
|---|---|---|---|
| | | | |
| | | | |

**Verification ledger.** Every citation, its identifier, and its status. A row with no identifier is a row that cannot be checked.

| # | Reference (short) | arXiv / DOI / ISBN | Status | How I opened it (date) | Direct or survey-attributed |
|---|---|---|---|---|---|
| 1 | | | verified / unresolvable / drop | | direct |
| 2 | | | | | survey: via ____ |

Rules that are not negotiable:
- [ ] Nothing in the bibliography that I have not opened. Anything reached through a survey is written as "*X (year), as surveyed by Y (year)*".
- [ ] Every unresolvable entry from a supplied list is logged as unresolvable, not quietly kept.
- [ ] The two identifiers I typed from memory were re-checked by resolving them (memory is where the wrong DOI comes from).

---

## 11b. Official rubric self-score (3 × 1–5)

Score before submitting. Below 3 on any dimension is a rewrite, not a polish.

**This 3×5 is the rubric that decides.** The skill's 100-point score (§7.1) was tested against its own corpus in v4.0.0 and demoted to a checklist: only 1 of 13 winners cleared its 70-point threshold, and its total correlates with quality tiers at ρ=0.53. Use it to find the dimension you have not addressed, never to decide you are finished.

| Dimension | The judge's question | My score | Weakest evidence in my draft |
|---|---|---|---|
| **Impact Potential & Innovation** | Is this actually new to the field, or replicating recent work? Would I share it with researchers? | /5 | |
| **Execution Quality** | Ambitious scope executed rigorously: validation, baselines, variance, interpretable results? | /5 | |
| **Presentation & Clarity** | Could this serve as a model for presenting this type of work? Number by page 2? | /5 | |

Hard limits to check on the same pass: ≤ 8 pages excluding references and appendices · abstract 150–250 words · theory of change present and first · "Limitations and Dual-Use / Ethical Considerations" appendix present · public data only · defence or methodology framing · adversaries publicly attributed.

---

## 12. Submission checklist

- [ ] Title is a claim (≤ 16 words), not a topic
- [ ] Abstract: 6-sentence engine, 2 numbers, 1 admitted limit, every clause pointed
- [ ] Contribution list: measure / propose / show / map
- [ ] Results headings are sentences
- [ ] Captions state findings
- [ ] One page-1 mechanism figure (optional bet)
- [ ] All references openable; no inherited citations; survey-attributed ones marked (§11)
- [ ] Closest-rival sweep logged, and the delta against each hit is one sentence
- [ ] README: one command reproduces the headline number
- [ ] 20 judge questions answered (§7.3)
- [ ] 3-minute demo delivered out loud
- [ ] No apology, no "novel", no future-work list
- [ ] Theory of change is the first paragraph and names a defender and a decision
- [ ] ≤ 8 pages excluding references/appendices; abstract 150–250 words
- [ ] "Limitations and Dual-Use / Ethical Considerations" appendix present
- [ ] Official rubric scored 3 × 1–5, weakest-evidence column filled
