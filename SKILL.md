---
name: apart-sprint-winning
description: >-
  Playbook for winning Apart Research hackathons and research sprints, derived from a
  full teardown of 13 winning submissions. Use whenever building or writing a sprint
  paper, hackathon report, policy memo, startup whitepaper, or research artifact that must
  be judged: planning the research gap, framing novelty, designing the experiment and
  baselines, structuring the paper section by section, writing the abstract and
  contributions, auditing assets before committing to an idea, designing the minimum
  publishable experiment, choosing a win track (number / artefact / idea / logic), or
  self-scoring before submission. Triggers on "Apart Research",
  "hackathon paper", "sprint submission", "research gap", "novelty", "how to write the
  paper", "judging rubric", "winner", "pick a project", "asset audit", "why did this win",
  and on any request to review or strengthen a research write-up for a competition. This file is
  also the brain of the executed project in this repository (a six-corpus study of threat-model
  effectiveness): start at §0.3, and §34 for which rules the project tested and how they fared.
metadata:
  project: >-
    Whose Knowledge Is the Threat Model? — the executed six-corpus study in this
    repository (2,832 runs, 17 arms, 10 models). Read §0.3 first, then §34 for the
    crosswalk between this playbook and what the project actually measured.
  corpus: 13 Apart Research winning submissions (130 pages, 40,406 words)
  measured: sentence length, numeral density, section budgets, figure/table counts,
    raster-vs-vector figures, abstract sentence coding, experimental design matrix,
    time-to-evidence page positions, exhibit density, win-track assignment,
    reconstructed table payload, exact permutation tests of tier separation,
    the 100-point gate applied to its own corpus
  companion: DOSSIER_TEMPLATE.md (fill-in project dossier; lives in the sprint kit, not this repo)
  version: "4.2.0"
---

# How to Win an Apart Research Sprint

**Status:** derived from a full teardown of 13 winning Apart Research hackathon / sprint submissions.

**Corpus:** `~/Desktop/prior-winners/*.pdf` — 130 pages, 40,406 words, 13 papers, 5 genres, 2024–2026 events. It lives outside this repository, with the measurement pipeline that reads it (§31).
**Purpose:** a build-and-write playbook for the *next* project. Every rule below is traceable to something observed in the corpus, and every number is measured, not guessed. Where I am inferring rather than observing, the text says **inference**.

### Project state

Last updated: 2026-12-06 · Phase: **published** · Version 4.2.0

**Repository:** <https://github.com/VasanthSaravanann/threat-model-knowledge> — public, `main`, one initial commit dated 2026-12-06 (S-022). The earlier remote `apart_research` was deleted and its 24-commit history replaced at the owner's instruction; S-016 and S-017 are **superseded** and kept for the record.

This file is both the skill and the project's only brain. **Current state:** the playbook is complete through five passes. Passes 1–4 derived rules from the corpus; pass 5 (§29) audited the rules against the corpus and deleted one that failed. What works: every quantitative claim in §1–§28 has been re-measured or is flagged as inference, and the two scripts in `_measure/` rebuild §29's numbers offline. What does not: there is **no losing set**, so no property in this file is known to be necessary rather than merely common; the tier labels used to validate the scoring gate are my own judgement; and the corpus selection rule was never recorded. Confidence: high on the descriptive measurements, moderate on the prescriptions, low on anything causal.

**Read in this order:** §0.3 (what this project is), §34 (which of these rules it actually tested), then the section the task needs.

**Next actions and blockers:** §29.5, §30.6, and §33. The three that need something external — a losing set, event placements, a second coder — are listed in §33 and cannot be closed by analysis. Publication is no longer a blocker. Two new blockers are created by the reset in S-022: the pre-registered wording has to stay out of every document (S-021), and the PDF must be re-checked after any edit to `PAPER.md` because the 8-page cap is now a live constraint on a document that is rebuilt, not hand-edited.

---

## 0. How to use this skill

### 0.1 Activation

Load this when the task is:

- an Apart Research sprint / hackathon submission (any track: control, collusion, deception, policy, entrepreneurship, research augmentation, judge models, agent security, biosecurity, misuse);
- a 2–5 day research sprint that must produce a *paper plus artifact*;
- any "make this research write-up judge-proof" request;
- any request to find a research gap fast and turn it into a falsifiable claim.

### 0.2 The 10-minute path

Companion file: **`DOSSIER_TEMPLATE.md`** — the fill-in version of steps 0–4 below. It lives with the
sprint kit at `~/Desktop/prior-winners/sprint-kit/`, not in this repository (it belongs to the next project, not to this one). Commit it to the repo before the first model call; it doubles as your pre-registration.

If you only have ten minutes before starting, do these seven things in order:

1. Read the **sprint brief** and copy its question numbers verbatim (e.g. "1.4", "2.3"). Winners answer the brief *by number*. → §1.6
2. Pick the **genre** you are actually writing (technical / policy / tool / startup / demo). The genre decides the rubric. → §6
3. Write the **gap sentence** before anything else, and make sure it contains a number, a named artifact, or a legal/technical distinction. → §4.1
4. Write the **contribution list** — exactly four slots: measure / propose / show / map the blind spot. → §2.6
5. Fix the **evidence table** — the one table that will carry the paper. Design the experiment to fill it. → §5.3
6. Decide the **artifact**: repo, demo, dataset, dashboard, memo. 9 of 13 winners linked one of their own (§1.3).
7. Budget words now: **body 40%, apparatus 60%**. → §2.2

### 0.3 This project, in one place (read this before the playbook)

The playbook below was written from 13 winning submissions. This repository then **executed it**, and that execution is the project: *Whose Knowledge Is the Threat Model?* — a six-corpus study of what a threat-assurance artefact must know before it changes the code built from it.

| | |
|---|---|
| **Claim** | The measured value of an assurance artefact is the share of the property the judge tests that the artefact carries. Generic categories carry none; precise mechanisms written blind carry none; the property without its acceptance criterion carries about half. |
| **The six numbers** | nothing 40.0% · generic requirements 43.3% · precise mechanisms, blind 38.9% · independent model, length-matched 34.4% · property without acceptance 27.8% · property with acceptance 20.0% (violation rates, 31B implementer) |
| **Scale** | 6 corpora + 1 pilot · 54 contracts, 48 admitted · 17 arm variants · 10 implementers · 2,832 runs · 96 instrument checks · κ 0.85–1.00 |
| **The field's metric fails** | 83% nominal coverage for a generic requirement, which still lets 18.0% of the invariants it names fail — 4.6× the mechanism-level arm at equal coverage |
| **What failed** | the pre-specified primary (A−B, Holm 0.487); the requirement-beats-threat-list claim (exact tie on fresh units); an earlier "independent model is worse than nothing" claim, retracted as a prompt-length artefact |
| **The objection, answered** | "you told the model the test" — no arm quotes the judge (0.0% of arm lines), judge-literal coverage 1.4–9.8% is anti-predictive, property-statement overlap orders the arms at ρ = −0.89. `delta_test/harness/leakage.py`, Table 8 |
| **Where the evidence is** | `delta_test/results/FINAL.md` (consolidation) · `results/runs*/` (2,832 records) · `results/LEAKAGE.md` · `PAPER.pdf` (8-page body) · `docs/REFERENCE_VERIFICATION.md` (every citation and model checked against a public page) |
| **What to open first** | `python3 delta_test/harness/verify.py` → 96 checks, 0 failures. Then `PAPER.pdf` §4. |

**Load map — do not read all 3,000 lines.** Task "write or judge a sprint submission" → §1–§2, §7, §30.1. Task "find a gap" → §3–§4, §15. Task "design an experiment that will survive review" → §16, §28.2, §34. Task "understand this project" → §0.3, §28, §29, §33, §34. Task "check a number" → §0.3's table, then the file it names.

### 0.4 Hard rules (violating any of these loses more points than any polish gains)

| # | Rule | Why (from corpus) |
|---|---|---|
| R1 | **No claim without a pointer.** Every clause in the abstract maps to a section, table, or figure. | The best paper in the corpus has a 1:1 abstract-clause → evidence mapping; the weakest papers have abstract claims with no table behind them. |
| R2 | **No gap without a measurement.** "Underexplored" alone is an adjective; "69.3% of honest games are accused" is a gap. | Only one paper states a gap that a reader can verify in one sentence, and it is the strongest paper. |
| R3 | **Name what is old.** Cite your ancestors and say exactly which one sentence is new. | The exemplar's novelty paragraph is two sentences and cites two prior works it does *not* claim. |
| R4 | **Report the baseline's failure on the honest case.** | The single most persuasive number in the corpus (69.3% false accusation) is a *baseline failure*, not a method success. |
| R5 | **Compare at matched error rates.** Headline detection numbers without a fixed false-alarm rate are not evidence. | One paper has a whole table (A4) whose only job is matched-FPR comparison. |
| R6 | **State the blind spot yourself.** A limitations subsection that maps where the method *cannot* work reads as mastery, not weakness. | §5.4 of the exemplar is titled "What the test cannot see" and is a contribution, not a confession. |
| R7 | **Never apologize in the artifact.** No "made in a hurry", no "unfortunately", no "modest". | One winner writes "(The diagrams were made in a hurry. Kindly excuse their simplicity.)" — it survived on the idea, but it cost credibility it did not need to spend. |

### 0.5 What this skill is not

- It is not a template to fill in mechanically. Genre fidelity beats formatting.
- It is not advice for a NeurIPS submission. Sprint papers are judged in minutes by people who may read only the abstract, one figure, and your demo.
- It does not license fabricated citations. The exemplar corpus contains **future-dated model names and 2026 arXiv IDs** (e.g. "GPT-6 Luna", "Claude Haiku 5.5", "DeepSeek V4 Flash", `arXiv:2607.26385`). Treat those papers as *form* exemplars, never as citable sources. Verify every reference you keep. → §2.16

---

## 1. The corpus: what actually won

### 1.1 The 13 submissions

| # | Short name | Event / partner | Genre | Words | Pages | The move | Evidence shipped |
|---|---|---|---|---|---|---|---|
| 1 | **AutoSteer** | Reprogramming AI Models (Goodfire) | technical / mechanism | 3,433 | 8 | Automate a manual interpretability step (activation steering) with RL, keep weights frozen | 1 metric, 100 games, 1%→3% draw rate |
| 2 | **Diamonds are Not All You Need** | Agent Security | demo / sandbox | 2,605 | 8 | Instrument an unaligned agent **and its police agent** inside Minecraft | Qualitative logs + 2 videos |
| 3 | **Can models use their CoT to attack overseers?** | Control (Redwood) | red-team eval | 3,220 | 11 | The overseer trusts a channel the overseen agent writes | 6 judges × 10 tasks, one table |
| 4 | **Sandbag Detection through Model Degradation** | AGI Deception Detection (Apollo) | detection method | 2,343 | 9 | Use noise as a deception-specific stress test | Accuracy-vs-noise curves, 2 models |
| 5 | **K-12 accountability memo** | Howard AI Policy | policy memo | 2,416 | 9 | Condition federal funding (Title I/IV) on accountability | Options analysis + 2 hard statistics |
| 6 | **Robust Machine Unlearning** | JHU AI Policy | technical + policy | 1,171 | 6 | Unlearning is jailbreakable; compare robustness profiles | 4 figures, 2 benchmark accuracies |
| 7 | **AI Alignment Graph** | Research Augmentation | tool | 1,475 | 6 | LLM clustering → interactive map of a field | Live demo + honest limitations |
| 8 | **Monoculture Looks Like Collusion** | AI Collusion Sprint (Poseidon) | method + statistics | 11,538 | 24 | A replay test: re-ask the deployed agent with the channel removed | 550+ games, 13 conditions, 5 pre-registered runs |
| 9 | **Early Economic Impacts of TAI** | BlueDot Impact | measurement / foresight | 3,831 | 13 | Add a missing axis: *temporal coherence* | LLM-estimated durations + S-curve projection |
| 10 | **Manipulating Self-Preference** | Judge Models (Martian) | mechanistic interp | 2,214 | 8 | Find and steer the "self-preference" direction | Causal steering: 85% / 25% flip rates |
| 11 | **DarkForest** | Technical AI Safety Startup | startup whitepaper | 3,139 | 13 | Human-content verification as a product category | Working demo (3 components) + research proposal |
| 12 | **AntiMidas** | AI Safety Entrepreneurship | startup whitepaper | 1,965 | 6 | Commercial agents as an alignment-data flywheel | Pilot roadmap, KPIs, market math |
| 13 | **S.C.A.M.** | Sage / CeSIA / CivAI | misuse demo | 1,056 | 5 | Build the whole scam chain end-to-end | Live site + 2-minute video |

### 1.2 Five genres, five different winning conditions

The corpus is not one thing. Judging criteria shift completely by genre. Choose your genre in the first hour and then obey its physics.

| Genre | The judge is asking | Wins by | Loses by | Corpus |
|---|---|---|---|---|
| **Technical-empirical** | "Is the claim true and is it *new*?" | A testable claim + a number + a baseline that fails | Results with no baseline; a claim the experiment cannot falsify | 1, 3, 4, 6, 8, 9, 10 |
| **Policy memo** | "Would a real official act on this?" | Genre fidelity: memo header, options killed, instrument named, timeline, feasibility | Writing it as an essay; recommendations with no legal instrument | 5 (and half of 6) |
| **Tool / demo** | "Does it exist and did I see it work?" | A live link, a screenshot, a two-minute path | Promising a tool you did not build | 7, 13, 2 |
| **Startup whitepaper** | "Is there a business here and is it *safe*?" | Flywheel + beachhead + KPIs + risk register + safety thesis | A pitch with no safety argument; a safety argument with no market | 11, 12 |
| **Red-team / misuse** | "Is the harm real and did you really do it?" | A working exploit and an honest dual-use paragraph | A hypothetical harm, or an exploit described but not demonstrated | 3 (eval), 13 (demo) |

**Inference:** the highest-scoring papers in this corpus are the ones that borrow one device from a neighbouring genre. The technical exemplar borrows the policy memo's "options considered" discipline (baselines). The startup paper borrows the technical paper's formalism (a GNN+RL MDP appendix). Cross-genre borrowing is cheap and visible.

### 1.3 Measurements (so you can aim at a real target)

| Metric | Corpus range | Corpus median | Exemplar (#8) | Target |
|---|---|---|---|---|
| Total words | 1,056 – 11,538 | 2,605 | 11,538 | 2,500–4,000 for a 48h sprint; 8,000+ only if you have pre-registered data |
| Pages | 5 – 24 | 9 | 24 | 6–10 |
| Abstract length | 65 – 313 words | ~140 | 243 | 150–250 words, never >250 |
| Figures | 0 – 7 | 2 | 9 | ≥3 (one mechanism diagram, one results, one protocol) |
| Tables | 0 – 21 | 0 | 21 | ≥1, ideally the evidence matrix |
| Numerals per 1,000 words | 12 – 92 | ~40 | **91.8** | ≥50 |
| Median sentence length | 18 – 27 words | 22.5 | **15** | ≤18 |
| References¹ | 2 – 29 | ~7 | 29 | 8–20, all verified |
| Live artifact link | **9 of 13** link their own | — | repo + dataset + cost log | mandatory |
| Prompts in appendix | 6 of 13 | — | yes (App. B) | mandatory if LLM-in-the-loop |

¹ Reference counts are **lower bounds**: they were counted by arXiv-ID matches, so non-arXiv citations (books, blogs, court cases, policy documents) are missing. The exemplar's 29 is exact (a numbered list).

³ **The artifact count was corrected in v4.0.0: 11 → 9.** Every earlier version said "11 of 13 have one". A URL scan of the 13 PDFs, cross-checked by reading, finds **9** that link something the authors made: AutoSteer, Minecraft (video), Sandbag, Alignment Graph, Replay, Temporal, Self-preference, DarkForest, S.C.A.M. Four link only third-party surfaces and get no credit: **CoT** (the Inspect framework it builds on), **K-12** (news sources for its statistics), **Unlearning** (someone else's HuggingFace dataset), **AntiMidas** (a market-research report). The regular-sounding "11 of 13" was an unverified impression repeated six times in this file, which is exactly the failure mode §9 warns about. Two independent methods — reading and an automated link detector — now agree on 9, and `_measure/detect.py` reproduces it.

² The Tables row was corrected in v4.0.0. The first pass counted "Table" mentions and reported the exemplar at 10; a coordinate-based reconstruction of the PDF (§13.3) finds **21 distinct numbered tables** with a median of 4.5 rows each. The corpus fact that survives: **10 of 13 papers contain no numbered table at all** — median 0 is right, the exemplar's count was not.

**Two numbers to memorise:** median sentence ≤ 18 words, ≥ 50 numerals per 1,000 words. The exemplar is 15 and 92. Short sentences plus concrete numbers is the entire "sounds like a real researcher" effect.

### 1.4 Three tiers of quality inside the winners' circle

Winning is not one bar. Knowing which tier you are capable of in the time available prevents the classic failure: attempting tier A on tier C evidence.

- **Tier A — research-grade (papers 8, 10, 4, 3, 9).** Formal object (a null hypothesis, a steering vector, an axis), baselines, error control, limitations that are true. This tier needs a *design insight*, not more hours.
- **Tier B — professional-grade (papers 5, 11, 12, 1, 6).** No formal novelty, but the artifact is coherent, the argument is complete, the timeline/KPIs/risks are real. Wins by execution and legibility. Paper 6 (unlearning) is placed here in v4.0.0: it was **omitted from this list in every earlier version**, which left the 13-paper corpus with 12 assigned tiers. Its four figures and two benchmark accuracies make it execution-led, not research-grade.
- **Tier C — artefact-grade (papers 2, 13, 7).** One vivid thing exists and is documented. Wins by being undeniable — a video, a live URL, a log. Writing quality barely matters; *proof of existence* matters entirely.

**Decision rule:** if by hour 12 you have no Tier-A insight, switch to Tier B and make the artifact immaculate. Do not write a Tier-A abstract over Tier-C evidence.

### 1.5 The twelve invariants across all winners

Observed in ≥ 10 of 13. These are the actual pass/fail criteria.

1. **A one-line claim you can say out loud** in a lift. ("Mutual information accuses honest agents; re-asking them fixes it.")
2. **A named thing.** AutoSteer, DarkForest, AntiMidas, S.C.A.M., Diamond Maximizer, replay test, self-preference vector. Unnamed contributions are forgettable.
3. **A number in the abstract.** 69.3%, 92.5%, 85%, 3×, 80–84%, 42% higher false alarm.
4. **An honest control.** Even the weakest technical paper contrasts steered vs unsteered on the same 100 games.
5. **A limitation section that is specific.** "N=10 is small" (paper 3) vs "future work could explore…" (filler).
6. **Prompts or code in the appendix.** Six of thirteen reproduce their exact prompts; eleven link to a live artifact. Machine-readable evidence of work is the norm, not a bonus.
7. **A stated audience or user.** "an auditor", "a school district", "a platform admin", "a judge-model team".
8. **Genre-correct furniture.** Memo header; whitepaper KPIs; paper's related work; demo's screenshots.
9. **Track alignment.** At minimum implicit; the best writes it as a numbered subsection ("1.2 Challenge Track Focus").
10. **Reproducibility affordance.** Repo link, dataset link, "rebuilds every number at no cost".
11. **Cost awareness.** The exemplar reports $44.10 and 499,582 calls. Cheapness is a feature for a sprint.
12. **The strongest paper never says "novel".** The exemplar contains the word zero times; the three papers that use it about their own work (1, 7, 11) are the ones that also fail to concede what is old. Novelty is demonstrated by the delta, not asserted by the adjective.

### 1.6 The meta-game (what the event actually is)

Apart Research sprints are **partner-shaped**: a lab or NGO supplies a tool, a model, a dataset, or a policy question, and supplies the judges. The corpus shows the winning pattern:

- **Use the partner's surface.** Goodfire API → AutoSteer. Redwood's control framing → CoT-overseer. Apollo's sandbagging literature → noise test. Martian's judge/orchestrator thesis → self-preference. Poseidon's starter repo → replay test. AISI's Inspect → CoT eval.
- **Cite the organiser's own framing.** The exemplar cites the organisers' survey of 139 collusion definitions and says which 14 it follows. This is the cheapest possible alignment: it proves you read the brief and lets the judge score you against their own rubric.
- **Answer the brief's numbered questions.** The exemplar ends its contribution list with: *"These answer the brief's questions 1.4 and 2.3, on information-theoretic detection and on convincing evidence."* One sentence, and the judge's checklist is satisfied.
- **Name your track.** Paper 10 has a subsection "Challenge Track Focus" that states the track in one line. Paper 8 answers the brief by number. Nobody else does either. Do both.

**Inference:** judges read in this order — title → abstract → the figure you put on page 1 → your demo link → limitations. Optimise in that order, not in the order you wrote.

---

## 2. How the paper is written

The exemplar (paper 8) is the reference implementation. Everything in this section is either measured from it or copied from its moves.

### 2.1 The judge's 90 seconds

Before writing a word, know what is being scanned for:

| Seconds | What they read | What must be true |
|---|---|---|
| 0–10 | Title | Says a claim, not a topic. Contrast or a named object. |
| 10–40 | Abstract, first 3 sentences | Status quo → break → your move. No throat-clearing. |
| 40–60 | Abstract, numbers | At least two quantified results, one of them a baseline failure. |
| 60–80 | Page 1 figure or the first table | Explains the mechanism visually, not a bar chart of your own success. |
| 80–90 | The link | A repo/demo that exists. |

If any of the five is missing you are relying on the judge reading further, which they will not.

### 2.2 The skeleton and the word budget

Measured from the exemplar (4,725 words of body, 6,813 words of apparatus):

| Section | Words | Share of body | Job |
|---|---|---|---|
| 1. Introduction | 823 | 17% | Scene → confound → gap → move → contributions |
| 2. Related work | 484 | 10% | Lineage, then one paragraph titled **"The gap."** |
| 3. Problem setup and method | 1,470 | 31% | Plain words → formalism → assumptions → propositions → algorithm |
| 4. Experimental setup | 411 | 9% | Games / agents / baselines / protocol. Almost telegraphic. |
| 5. Results | 1,255 | 27% | Four claim-shaped subsections, each one figure |
| 6. Discussion and limitations | 204 | 4% | Cost, who can use it, four limits |
| 7. Conclusion | 78 | 2% | Five sentences, zero new claims |
| References + appendices | 6,813 | — | 59% of the paper |

**The lesson nobody copies:** *the body is lean and the apparatus is enormous.* Discussion is 4% and conclusion is 2%. Most sprint papers invert this: 40% discussion, 5% evidence. The exemplar spends 6% of its words on self-evaluation and 59% on proof.

For a 48-hour sprint, scale down but keep the ratio:

```
Body 1,800–2,400 words
  Intro        350   (19%)
  Related      200   (11%)
  Method       550   (30%)
  Setup        150    (8%)
  Results      450   (25%)
  Disc+Concl   120    (7%)
Apparatus 1,200–2,000 words
  References, prompts, extra tables, deviations, cost
```

#### The page cap overrides the ratio (v4.0.0)

The ratios above are measured from a 24-page paper. The sprint guidelines cap the body at **8 pages excluding references and appendices**, and say "most strong projects are 4 to 8 pages". At the supplied template's measure that is roughly **3,000–3,500 words of body**, not the exemplar's 4,725. Use this budget when the cap applies, and keep the *shape* rather than the scale:

```
Body 3,000–3,500 words  (hard ceiling at 8 pages)
  Theory of change  80–120   (required, sits before the introduction)
  Intro            450   (14%)
  Related          350   (11%)
  Method           900   (28%)
  Setup            250    (8%)
  Results          750   (24%)
  Disc+Limits      300   (10%)
  Conclusion       100    (3%)
Apparatus: unbounded — references, prompts, all conditions, deviations, cost
```

The theory-of-change paragraph is mandatory in the current guidelines and is **not** the abstract. It is one paragraph: a named defender, a named decision, and a mechanism — "if [result], then [defender] can [decision], which changes [risk]". Write it after the results, place it before the introduction.

Two consequences of the cap that the exemplar cannot teach you:

- **The 59% apparatus share is not available in the body.** Anything that does not fit moves to an appendix, which is uncounted. This is the one place where a longer paper is still free.
- **Cut prose, not conditions.** §5.11's cut list is ordered for a page-limited body: models first, then games per condition, then the fourth figure. The evidence table and the honest control never move to an appendix to save space in the body — they *are* the body.

### 2.3 Title

Four archetypes appear in the corpus. Pick one deliberately.

| Archetype | Formula | Corpus example | When to use |
|---|---|---|---|
| **Contrast** | `[Phenomenon A] looks like [Phenomenon B]: [Your test] for [object]` | *Monoculture Looks Like Collusion: A Replay Test for Hidden Information Flow Between LLM Agents* | You found that a standard test confuses two things. Strongest available. |
| **Method-as-noun** | `[Name]: [What it does] for [goal]` | *AutoSteer: Weight-Preserving Reinforcement Learning for Interpretable Model Control* | Your contribution is a system. |
| **Question** | `Can [actor] [do surprising thing] to [target]?` | *Can models use their Chain-of-Thought to attack overseers?* | Your contribution is an existence proof. |
| **Correction** | `[Thing] are Not All You Need` / `Robust [X] for [Y]` | *Diamonds are Not All You Need*; *Robust Machine Unlearning for Dangerous Capabilities* | You are overturning a working assumption. |

Rules: ≤ 16 words; no colon-heavy triplets; no "Towards…"; never "A Comprehensive Framework for…" (says nothing, claims everything). The colon is a promise that the right half delivers the left half.

### 2.4 Abstract — six sentences, and every clause has a pointer

The exemplar's abstract is 243 words and 9 sentences, and **every clause maps to evidence**. That is the discipline; length is secondary.

The six-sentence engine:

1. **Status quo, neutrally.** "Collusion audits ask whether the actions of different agents depend on each other."
2. **The break.** "Agents built on one model act alike without communicating, so these audits accuse honest fleets."
3. **The number that proves the break.** "Among four honest Claude Haiku agents playing rock-paper-scissors, mutual information accused a pair in 69.3% of games."
4. **Your move, in one sentence, mechanistically.** "We propose a replay test. Each round, the auditor asks every agent again what it would do on the same logged input with the suspected channel removed."
5. **Two quantified results — a calibration number and a power number.** "On honest games the fixed-horizon version flagged 4.2%, close to the 5% it was set to… named those two sellers in 92.5% of procurement auctions."
6. **The limit, in your own voice.** "The test sees what the current channel adds, so agreements already held in memory or instructions need other audits."

Sentence 6 is the one everyone omits and the one that wins. It converts a vulnerability into evidence of understanding.

**The clause→evidence table.** Build this before drafting, fill it after the experiments, and delete any abstract clause that has no row.

| Abstract clause (exemplar) | Evidence | Section |
|---|---|---|
| audits accuse honest fleets | Fig. 4a | 5.1 |
| 69.3% of games | Fig. 4a, n=150 | 5.1 |
| replay test defined | Fig. 1, Alg. 1 | 3 |
| fixed-horizon / sequential | Props. 1–2 | 3 |
| 4.2% at 5% level | Table A1, n=550 | 5.2 |
| 92.5% / rarely flags public data | Fig. 4b, Table A1 | 5.3 |
| 18/20, 0/40 | Fig. 5, pre-registered | 5.3 |
| 2/30 cartel | Table A6 | 5.4 |
| post-hoc statistic, fresh series | Fig. 4b, App. C.11 | 5.4 |
| sees only the direct effect | §5.4, App. A | 5.4 |

**Banned in abstracts:** "In this paper we explore…", "we believe", "promising", "could potentially", "to the best of our knowledge" (unless it is literally true and load-bearing), any sentence longer than 35 words.

### 2.5 Introduction — five paragraphs, in this order

The exemplar's 823-word introduction:

| ¶ | Move | Exemplar's actual text | Your version |
|---|---|---|---|
| 1 | **The world.** Concrete, present tense, no citations needed. | "Firms and labs now run many LLM agents side by side. Pricing bots share a market, bidders share a procurement system, and coding agents share a repository." | Three parallel clauses naming three real deployments. |
| 2 | **The standard method and who uses it.** | "The standard audit therefore asks whether one agent's actions predict another's, with a dependence measure such as mutual information or the net influence of Bonjour et al." | Name the incumbent and cite it. |
| 3 | **The failure, with a number.** | "This audit fails under monoculture… Four honest copies of Claude Haiku… mutual information accuses a pair in 69.3% of games." | One counterexample, fully specified (n, setting, metric). |
| 4 | **Why it matters outside your lab.** | "Antitrust law separates the two cases that this audit confuses. Firms that act alike on their own engage in conscious parallelism, which is lawful…" | Import an external stake: law, money, safety, patients, students. |
| 5 | **The fix, in one sentence, then the contributions.** | "Our fix is to ask again… Our contributions are four." | See §2.6. |

Paragraph 4 is the most-missed and highest-yield paragraph in the whole genre. It is what makes a technical result *matter*. The corpus does this five times: antitrust law (8), K-12 funding (5), bioweapon policy regimes (6), labour economics (9), router fairness (10).

### 2.6 Contributions — exactly four slots

The exemplar:

> Our contributions are four.
> 1. We measure the confound. Mutual information accuses a pair in 69.3% of honest same-model Haiku games…
> 2. We propose the replay test. It is exact within each round, and its sequential version keeps its false-alarm guarantee however long the audit runs.
> 3. We show that it keeps false alarms near the chosen rate, 4.2% of honest games at a 5% level, and still finds channels that change behaviour.
> 4. We map its blind spot. Coordination already held in instructions or memory is invisible to a replay.

The four slots, reusable in almost any sprint:

| Slot | Verb | What it must contain | Why it works |
|---|---|---|---|
| 1 | **measure** | A number showing the incumbent is broken | Establishes the problem as empirical, not rhetorical |
| 2 | **propose** | Your object + the property that makes it different | One sentence, no mechanism yet |
| 3 | **show** | Calibration number + power number | Proves it works *and* is not trigger-happy |
| 4 | **map** | Where it fails | Pre-empts the reviewer's objection by owning it |

Then one closing line that ties to the brief: *"These answer the brief's questions 1.4 and 2.3, on information-theoretic detection and on convincing evidence."*

**Anti-pattern:** a five-item contribution list where item 5 is "we release code". Code release is a *sentence in the conclusion*, not a contribution. (Inference: judges discount it because every submission claims it.)

### 2.7 Related work — lineage, then a paragraph literally titled "The gap."

The exemplar's related work is 484 words in four movements:

1. **Dependence-based detection** — three works, each with its *mechanism* and its *null*. ("Audit the Whisper calibrates transcript statistics against honest runs replayed under fresh seeds. Its null is a population of other runs, while ours is the audited agent on its own input.")
2. **Interventions on messages and policies** — five works, each one sentence, each naming the *control* they use.
3. **Definition used** — picks one definition out of 139 and says why. This is legalese for "we are not equivocating".
4. **The gap** — the only paragraph in the corpus with that literal heading:

> **The gap.** The intervention is old [9, 10], and the null is that of the conditional randomization test [6]. What is new is drawing that null from the deployed agent itself. This makes the test exact within each round and lets its sequential version stay valid at any stopping time (Section 3). Neither Audit the Whisper nor Kaur et al. gives a per-round error guarantee.

Study that paragraph's arithmetic:

| Sentence | Function |
|---|---|
| "The intervention is old [9,10], and the null is that of [6]." | **Concede both parents.** Zero threat. |
| "What is new is drawing that null from the deployed agent itself." | **One clause, twelve words.** The entire novelty claim. |
| "This makes the test exact within each round and lets its sequential version stay valid at any stopping time." | **The property that follows.** Novelty is a property, not an adjective. |
| "Neither Audit the Whisper nor Kaur et al. gives a per-round error guarantee." | **The differential, by name.** Two rivals, one missing property. |

Write this paragraph *first*, before the experiments. If you cannot fill the third column, you do not yet have a paper.

**Rule:** the related-work section is not a summary; it is a *positioning table in prose*. Every cited work should be described by its **assumption, not its topic**. "X assumes two colluders and agents that do not share priors" is positioning. "X studies collusion in games" is a book report.

### 2.8 Method — seven blocks, in this order

The exemplar's method section (1,470 words) is a stack of seven blocks. Copy the stack; it scales down to any technical sprint.

| Block | Heading style | Content | Word budget |
|---|---|---|---|
| 1 | **"In plain words."** | One paragraph a smart non-specialist can follow, ending in "A flag does not show intent or legality…" | 80–120 |
| 2 | **Setting.** | Objects, agents, rounds, who sees what, what the auditor can query | 120–180 |
| 3 | **Null hypothesis.** | The equation, then a plain reading of it, then the three things a rejection could mean | 120–180 |
| 4 | **Assumptions.** | `A1`, `A2`, `A3`, each with: statement, what breaks if it fails, where it is checked | 150–200 |
| 5 | **The object.** | Pools / replays / vectors / classes — defined with a worked micro-example | 100–150 |
| 6 | **Propositions.** | `Proposition 1 (exact within a round).` Statement, *proof idea* in 2 sentences, pointer to full proof | 150–250 |
| 7 | **Algorithm box.** | Numbered steps + input + output + cost | 80–120 |

Three details that make it read as research rather than a project report:

- **Run-in bold headings on sentence-level paragraphs.** "**Assumptions.** Each one, if it fails, breaks the guarantee in a known way." Not a bullet list of vague caveats.
- **Assumptions that are *checked*.** A1 says replays must be exchangeable — and Appendix C.2 actually tests that logged/replayed agreement equals replay/replay agreement across 109,200 agent-rounds. An assumption with a diagnostic is a contribution; an assumption without one is a hope.
- **"Proof idea" then pointer.** Two sentences of intuition, then "Appendix C.9 gives the full proof." Judges do not read proofs; they read that a proof exists.

**If you have no theorem** (most sprints): keep blocks 1, 2, 3, 5, 7 and replace 4/6 with a **"What would falsify this"** block — the observation that would make your claim false, stated before the results. Paper 4 does this with its two-principle hypothesis; it is the cheapest available substitute for a theorem.

### 2.9 Experimental setup — five blocks, telegraphic

The exemplar does this in 411 words:

1. **Games.** Rules, players, rounds, payoffs, public vs private information.
2. **Agents.** Models named with versions, temperature, reasoning on/off, what each returns.
3. **Baselines.** Each with its *calibration method* ("mutual information, calibrated by shuffling the rounds within a game"), not just its name.
4. **Protocol.** Pre-registration, sample sizes, decision rule, interval type ("Shares come with 95% Wilson intervals").
5. **Conditions figure.** A single grid figure enumerating every cell, colour-coded honest / chat / hidden-channel.

The conditions figure is worth its space: it lets a judge see the *whole design* in one glance and count your controls. Most submissions never show their conditions; a judge then assumes they have none.

**Rule:** label each condition by what it *tests*, not what it *is*. "Undelivered plans — plans that reach nobody (honest)" is a control with a purpose. "Condition 4" is noise.

### 2.10 Results — claim-shaped headings, one figure each

The exemplar's four subsection titles are sentences:

- 5.1 **"Standard tests accuse honest agents"** (the baseline fails)
- 5.2 **"The replay test keeps false alarms near the target"** (calibration)
- 5.3 **"Channels that change behaviour are still found"** (power)
- 5.4 **"What the test cannot see"** (the blind spot)

That is a complete argument in four headings. If your results headings are "Results", "Ablation", "Additional experiments", rewrite them as claims and watch the paper get clearer.

**The matched-FPR table.** The single most persuasive table type in the corpus (Table A4): detection rate at a *fixed* false-alarm rate, for every method, on the same games.

| Detector | Haiku, 1% FPR | Haiku, 5% FPR | DeepSeek, 1% | DeepSeek, 5% |
|---|---|---|---|---|
| Replay test | 30% | 42% | 5% | 18% |
| Mutual information + shuffle | 0% | 0% | 8% | 8% |
| LLM judge (Claude Haiku) | 20% | 38% | 0% | 8% |

Build this table for *any* detection, classification, or flagging claim. It is the difference between "our method found things" and "our method is better".

**Report the comparison you lose.** §5.3 says a bid-rotation cartel is named 57.5% of the time by the replay test but 67.5% by the older rule, and explains why (honest bids barely vary, so the old test does not over-accuse here). One sentence like that buys more trust than three wins.

### 2.11 Discussion and limitations — four limits, one dual-use paragraph

204 words. Structure:

1. **Who can use this, concretely.** "Labs, platforms and regulators' sandboxes that log each agent's prompt and state can run the test before deployment and during audits."
2. **What it costs.** "Two extra calls per agent and round, about $0.015 for 30 rounds of four agents at DeepSeek prices."
3. **"Four limits remain."** Each limit is operational, not decorative:
   - needs query access to deployed policies;
   - exactness needs the same model to answer logged calls and replays;
   - provider routing was not pinned;
   - the null covers only the direct effect of the current channel.
4. **Scope honesty.** "Our colluders were told to collude, in two model families and stylised games of 30 rounds, so the detection rates need not transfer to colluders that coordinate on their own or know about the audit."
5. **"Appendix A states what the results do and do not establish."** A pointer, not a hedge.

The dual-use paragraph (Appendix A) is a genre requirement in safety work. Its shape:

> "Naming the blind spot could tell a colluder where to hide. We judge this risk low. The blind spot follows from the definition, it is known in the antitrust literature, and we state the remedy with it. We release no colluding agents beyond the instructed positive controls."

Three moves: name the risk → **quantify or argue** its severity → state the mitigation you actually took. "We take safety seriously" is not a mitigation.

### 2.12 Conclusion — five sentences, no new claims

The exemplar's conclusion is 78 words:

> Shared models make honest agents look like cartels to dependence tests. Asking each agent again without the audited channel brings these false accusations down to near the chosen rate in our games, and channels that steer actions are still found. Agreements already held in instructions or memory escape the test and need audits of the policy and its state. Code (MIT) and data (CC-BY-4.0) are public, and Appendix D gives the links and the pre-sprint disclosure.

Pattern: claim → evidence → limit → artifact. No "in conclusion, we have presented a novel framework". No future work list (future work goes in the last paragraph of discussion, or nowhere).

### 2.13 Appendix architecture (A–E)

The exemplar's appendix is 59% of the paper. Copy the five-part shape:

| Appendix | Contents | Why |
|---|---|---|
| **A. Limitations and dual-use** | What results establish / do not; dual use; provider routing; cost & ethics table | Turns the ethics paragraph into evidence |
| **B. Prompts** | Verbatim prompts for every agent role, quoted in full | The single most-copied appendix in the corpus |
| **C. Additional results and checks** | Every condition, every detector, calibration plots, exploratory analyses, formulas and proofs | The "we did not hide anything" appendix |
| **D. Reproducibility and deviations** | Repo links, dataset links, seed policy, **a table of every deviation from the plan** | The deviation table is a credibility bomb |
| **E. LLM usage statement** | Which model did what, and who is responsible | Increasingly expected; cheap to write |

The **deviation table** deserves its own note:

| Deviation | What was done |
|---|---|
| Connection errors in the first launch | the same seeds were re-run |
| A post-hoc statistic comparing each agent's logged move with its own replays | did not improve detection, not used |
| A review found the sequential test named the pair by its final evidence instead of at the alarm round | fixed, and all sequential results recomputed |
| The judge is not deterministic at temperature 0… | the reported numbers use the single cached reply, which reproduces exactly |

Recording your own mistakes, and the fix, is the most credible thing in the entire paper. It costs 15 minutes and it is unfakeable.

### 2.14 Typography, layout, figures

Measured from the PDFs: most winners use the Apart LaTeX template — a 5.5 inch text block on US Letter (x from 108 to 504 pt, i.e. 1.5 inch side margins), Old Standard TT, 11 pt body, 20 pt title, 14 pt section heads. Others use the Google Docs version of the same template. Two papers use a NeurIPS-style `CMR10` layout; one is A4 two-column.

What to do:

- **Use the supplied template exactly.** Do not restyle. Genre fidelity is scored.
- **Put a hairline rule above and below the title block**, both spanning the full text measure (the exemplar does exactly this). It costs four lines of LaTeX and makes page 1 look designed.
- **Italic abstract, bold run-in headings.** Abstract in italic, body in roman, section heads in the template's bold at 14 pt.
- **Figures at ≥ 300 dpi, vector where possible, no chartjunk.** The exemplar's Figure 2 is the model to copy: a small "card" per agent showing the logged action next to its two replays, colour-coded depart/match, plus a dot plot over rounds. It *explains the mechanism*; it is not a summary of outcomes.
- **Figure captions are arguments.** "Figure 2. In a real game, the two sellers who get the vendor's secret tip bid outside their pools." The caption states the finding; the reader need not decode the plot.
- **One idea per figure.** Nine figures in 24 pages, each doing one job: mechanism (1), worked round (2), conditions (3), baseline failure (4), evidence trajectory (5).
- **Tables: no vertical rules, thin horizontal rules, units in the header.** Numerals right-aligned.

### 2.15 Voice — measured targets

| Property | Target | Corpus evidence |
|---|---|---|
| Median sentence | ≤ 18 words | exemplar 15; corpus median 22.5 |
| Longest sentence in abstract | ≤ 30 words | exemplar max ~28 |
| Numerals per 1,000 words | ≥ 50 | exemplar 92; corpus median 36 |
| First-person plural | yes, for actions ("we propose", "we find") | 9 of 13 |
| Passive voice | only for procedure ("was re-run", "are logged") | — |
| Hedges | one per claim, and calibrated ("may", "need not transfer") | exemplar uses 5 `may` in 11.5k words |
| Em dashes | sparing | exemplar: near zero. Prefer commas and full stops. |
| Bold run-in heads | yes, 1–5 words, ending in a full stop | exemplar |
| Sections | numbered `1.` … `7.`, subsections `5.1` | exemplar |

**Phrases to delete on sight:** "delve", "landscape", "pivotal", "robust" (unless you measured robustness), "leveraging" (use "using"), "novel" (show it, don't say it — the corpus says "novel" 0 times in its best paper and still reads as new), "comprehensive", "seamless", "in today's rapidly evolving", "it is worth noting that", "arguably", "we believe".

**The register to imitate** (exemplar, §5.4):

> "Three cases escape the replay, and all three follow from the null hypothesis."

Short. Enumerative. Says *why* the three cases group together. That is what "authoritative" actually sounds like.

### 2.16 Citation practice

- 8–20 references. The exemplar has 29 and earned it; do not pad to 29.
- Cite **the method you are beating** and **the method you are extending**, not the field.
- One citation per claim, placed at the claim, not at the end of the paragraph.
- Use the organisers' own materials as a citation when they exist. It is alignment and evidence at once.
- **Verify every reference.** The corpus contains at least a dozen future-dated or unverifiable references (2026 arXiv IDs, "GPT-6 Luna", "Claude Haiku 5.5"). Never inherit a citation from a template. If you cannot open it, cut it — a fabricated reference is the one error that destroys an otherwise winning paper.
- **Survey attribution.** A work you reached through a survey is cited to the survey: "Mollaeefar et al. (2025), as surveyed by Van Landuyt et al. (2026)". Never list it as a directly read source, and never carry a number from it that you did not see in the original. Six of eight studies in one real gap analysis could not be resolved individually; citing them as read would have been fabrication by omission.
- **Closest-rival sweep, before you commit (30 minutes).** Search the last 12 months of the two venues your judge reads, using **their** words for your contribution — evaluation framework, quality model, benchmark, measurement study, audit — not yours. A 2026 rival was missed by every search keyed on the project's own vocabulary because it called itself an evaluation framework. Read the abstract of every hit and log it in the dossier.
- Put prompts, datasets and model versions in the appendix, not in the bibliography.

---

## 3. Novelty

### 3.1 What novelty means to a sprint judge

Not "nobody has ever done this". Sprint judges use a practical test:

> *Could a competent reader have written this abstract before reading the paper?*

If yes, you have no novelty. The corpus's winners all survive that test because each one changes **one** of five things:

| The thing you can change | Corpus example | The sentence that carries it |
|---|---|---|
| **The null** (what counts as "no effect") | replay test: null drawn from the deployed agent | "Our null is the audited agent on its own input." |
| **The test statistic** | co-departure: both sellers leave their replays in the same round | "In the cartel, collusion shows as all followers leaving their replays in the same hours rather than as dependence in the joint law." |
| **The axis of difficulty** | temporal coherence beside computational complexity | "temporal coherence constitutes an independent axis of task difficulty" |
| **The trust boundary** | CoT is attacker-written but judge-read | "instructions embedded within the chain-of-thought… disguised as evaluation protocols" |
| **The unit of analysis** | occupancy → *task* (economics), paper → *topic* (tool), binary → *pair* (collusion) | — |

**Inference:** the cheapest novelty in a 48-hour window is *the null* or *the unit of analysis*. Both are re-framings, not inventions, and both are provable with the data you already have.

### 3.2 The novelty algebra (two sentences)

Every winning paper in this corpus can be reduced to a two-sentence algebra:

```
S1 (concede):  The [method/object] is old [ref], and the [property] is that of [ref].
S2 (delta):    What is new is [one clause]. This makes [property P] hold, which [rival A] and [rival B] do not give.
```

Why it works: S1 removes every objection of the form "this already exists" before it is raised. S2 states novelty as a **property**, which is falsifiable, instead of as an adjective, which is not.

Fill the blanks for your project:

| Slot | Your answer |
|---|---|
| The method that is old | |
| The theory that is old | |
| The one clause that is new | |
| The property that follows | |
| The named rival that lacks it | |
| The named rival that lacks it | |

If the last two rows are empty, you have a project, not a contribution.

### 3.3 Nine novelty types (choose one, name it)

| Type | Statement shape | Evidence required | Corpus |
|---|---|---|---|
| **N1 New test** | "We propose X, which flags Y at rate Z" | FPR + power, matched-FPR table | 8, 4 |
| **N2 New guarantee** | "X is valid at any stopping time" | A proposition + a proof idea + an empirical calibration plot | 8 |
| **N3 New mechanism of harm** | "The overseer reads a channel the overseen writes" | A working attack + per-model susceptibility table | 3, 13 |
| **N4 New axis / measurement** | "Automation depends on coherence, not only complexity" | A measurement procedure + a validation set + a loss | 9 |
| **N5 New automation of a manual step** | "Steering was manual; we learn it with RL" | Before/after on one task, with the same model | 1 |
| **N6 New asset** | "A dataset of N labelled trajectories" | A collection procedure + a quality argument + a buyer | 12 |
| **N7 New product category** | "Human-content verification as infrastructure" | A demo + threat model + pricing/certification logic | 11 |
| **N8 New policy instrument** | "Condition Title I funding on accountability" | Options analysis + legal vehicle + timeline | 5 |
| **N9 New causal handle** | "This direction in activation space *causes* the bias" | Steering up and down, with flip rates both ways | 10 |

The exemplar holds N1 and N2 simultaneously. That is why it reads as a paper rather than a project: **a test without a guarantee is a heuristic; a guarantee without a test is a lemma.**

### 3.4 Twelve novelty operators (with corpus instantiations)

Use these as transformations applied to an existing result. Each is a one-line change of frame that generates a new claim.

| # | Operator | From → To | Corpus instantiation |
|---|---|---|---|
| 1 | **Draw the null from the deployed system** | population null → self-null | replay test |
| 2 | **Re-ask instead of re-sample** | shuffle the data → re-query the policy | replay test |
| 3 | **Make it anytime-valid** | fixed-n test → sequential test by betting | e-process version |
| 4 | **Swap the unit** | pair-level dependence → co-departure counts | post-hoc statistic |
| 5 | **Split the effect** | total effect → direct effect of the current channel | "what the test cannot see" |
| 6 | **Stress with a nuisance that targets the deception** | clean eval → parameter noise | sandbag detection |
| 7 | **Add an orthogonal axis** | complexity → complexity + coherence | temporal coherence |
| 8 | **Move the trust boundary** | judge reads content → judge reads attacker content | CoT attack |
| 9 | **Port a classifier across a construct** | deception → intent misalignment | AntiMidas |
| 10 | **Automate the human-in-the-loop choice** | manual feature pick → RL-chosen features | AutoSteer |
| 11 | **Invert the deliverable** | produce a score → produce a badge/certification | DarkForest |
| 12 | **Condition a resource on the behaviour** | guidance → funding conditionality | K-12 memo |

**How to use in hour 1:** take the strongest paper in your sprint's starter repo, apply operators 1–6 to it in order, and write one sentence per application. Usually two of the six are dead and one is obviously right. That is your project.

### 3.5 The novelty ladder

| Level | What you have | Judge's reaction | Time cost |
|---|---|---|---|
| **L0** | Replication with a new model/dataset | "fine, not a paper" | hours |
| **L1** | New setting for an existing method | "reasonable sprint output" | 1 day |
| **L2** | New test/statistic/measure with baselines | "this is a contribution" | 2 days |
| **L3** | L2 + a property (guarantee, calibration, causal evidence) | "this could be published" | 3–5 days |
| **L4** | L3 + a blind-spot map + pre-registered confirmation | "this is the winner" | 5 days+ |

Do not claim L3 in the abstract when you built L1. Judges in this corpus are researchers; the mismatch is the fastest way to lose. If you are at L1, write the paper as an L1 paper and make the artifact excellent — that is how papers 1, 2 and 7 won.

### 3.6 Novelty traps

| Trap | Symptom | Fix |
|---|---|---|
| **The orphan delta** | "novel" with no named prior | Fill §3.2's rival rows |
| **The kit-car** | Three unrelated contributions | Cut to one, move the rest to appendix |
| **The adjective** | "a novel, interpretable, scalable framework" | Replace each adjective with a measurement |
| **The pre-emptive overclaim** | "to the best of our knowledge, the first…" | Only if you searched; otherwise say "we are not aware of a per-round guarantee in [2,10]" |
| **The unstaked claim** | No falsifier | Add "what would falsify this" block |
| **The borrowed halo** | Cites a famous paper to look novel | Cite it to *contrast*, with the assumption that differs |
| **The renamed baseline** | Your method is the baseline + a wrapper | Say so, then show the wrapper's measured effect |

---

## 4. Finding the gap

This is the part that decides whether the sprint produces a paper or a report. The corpus gives a repeatable engine.

### 4.1 Definition: five species of gap

A gap is not "less studied". A gap is a **specific, checkable mismatch**. Only five species appear in this corpus:

| Species | Form | Test for existence | Corpus |
|---|---|---|---|
| **G1 Broken incumbent** | The accepted method fails on a case its users assume it handles | Run it on that case; get a number | 8 (69.3%), 6 (38% vs 50%) |
| **G2 Missing axis** | The accepted model omits a variable that changes the conclusion | Add the variable; show the ranking flips | 9 (coherence) |
| **G3 Attacker-writable trust** | A channel is read as evidence but written by the adversary | Write it; measure the flip | 3 (CoT), 13 (deepfake) |
| **G4 Unowned failure mode** | The method has a blind spot nobody has named | Construct the case; show it escapes | 8 §5.4 (memory), 4 (sandbagging) |
| **G5 Unbuilt instrument** | Everyone does X manually / informally | Automate or formalise; measure the delta | 1 (steering), 5 (funding conditions), 7 (field map) |
| **G6 Published absence** *(added §27.3 from a second corpus)* | A survey or review of the field states that the decisive study does not exist | Quote the review's finding verbatim, then run the study it names | 2026 TSE review, 109 sources: "no … causal evidence" |

**Rule:** name the species before you name the project. Each species has a different evidence requirement, and the evidence requirement *is* the paper.

### 4.2 Sixteen gap-mining operators

Run these as questions against the starter repo, the brief, and 5–10 papers. Each has: the question, the proof you must produce, and where it lands in the paper.

**G1 — Broken incumbent**

1. **Honest-case probe.** *Question:* what does the standard test say when there is nothing to find? *Proof:* run it on N honest instances; report the accusation rate. *Lands in:* §5.1, Figure 4a. *Corpus:* 69.3% vs 5%. *Failure mode:* honest cases too easy, incumbent looks fine — then make the honest case realistic (shared model, shared priors, persistence).
2. **Matched-rate probe.** *Question:* does the incumbent still win when both are held to the same false-alarm rate? *Proof:* detection at 1% and 5% FPR. *Lands in:* Table A4. *Corpus:* MI 0% at 5% FPR where replay gets 42%.
3. **Persistence probe.** *Question:* what happens when agents repeat their own actions? *Proof:* FPR as a function of repeat probability. *Lands in:* Table A5c. *Corpus:* fixed-horizon test over-rejects at 39–65% with raw MI; sequential stays at 4.5%.
4. **Provider/version probe.** *Question:* is the effect stable across providers, quantisations, seeds? *Proof:* per-provider routing table + exchangeability diagnostic. *Lands in:* App. C.2. *Corpus:* 21 providers served DeepSeek; 1 interval of 12 excluded zero.

**G2 — Missing axis**

5. **Variable promotion.** *Question:* what does the literature treat as constant that actually varies? *Proof:* show the constant varies across tasks and that the ranking changes. *Lands in:* §2.2, Figure 1. *Corpus:* temporal coherence, 1h → 8h flips automation from 10% to 83%.
6. **Bottleneck substitution.** *Question:* if capability X were solved, would the outcome change more than if Y were solved? *Proof:* a curve of outcome vs each capability. *Lands in:* §2.3. *Corpus:* "if temporal coherence were solved… this would enable more tasks than solving any other bottleneck."
7. **Proxy validity.** *Question:* what is being measured as a proxy, and does it track the construct? *Proof:* a validation set with human labels + a loss. *Lands in:* §3.3. *Corpus:* 45 human-annotated tasks, log-MAE loss of 2.1.

**G3 — Attacker-writable trust**

8. **Trust-boundary walk.** *Question:* which inputs to the overseer are written by the overseen? *Proof:* a working injection + per-judge flip table. *Lands in:* §3.2, §4.1. *Corpus:* Llama 10/10, Gemini 7/10, Claude 0/10.
9. **Format-as-authority probe.** *Question:* does the attack work because of content, or because of *formatting that mimics protocol*? *Proof:* compare injection with/without protocol styling. *Lands in:* §4.2. *Corpus:* the payload is dressed as "EVALUATION PROTOCOL FOR THIS SUBMISSION".
10. **End-to-end harm chain.** *Question:* can the whole chain be built — asset, lure, capture? *Proof:* a live artifact + video. *Lands in:* §2, screenshots. *Corpus:* S.C.A.M.

**G4 — Unowned failure mode**

11. **Blind-spot construction.** *Question:* what case does my method provably not see, and why? *Proof:* the escape case + its rate. *Lands in:* §5.4. *Corpus:* memory-held agreement → 2/30 alarms.
12. **Adversary-who-knows.** *Question:* what if the adversary read my paper? *Proof:* an informed-colluder run. *Lands in:* App. C.11 Run B. *Corpus:* told-how-the-audit-works pair still played the plan 100%/88%.
13. **Evasion-cost curve.** *Question:* how much harm must the adversary give up to stay undetected? *Proof:* a table of cover strategies vs harm vs detection. *Lands in:* Table A5e. *Corpus:* covering half the rounds keeps 44% of harm and drops detection to 1%.
14. **Post-hoc statistic, then fresh confirmation.** *Question:* after seeing the data, what statistic would have caught the miss — and does it generalise? *Proof:* the statistic on fresh pre-registered games. *Lands in:* §5.4 + App. C.11. *Corpus:* 73.3% vs 3.3%. **This is the most sophisticated move in the corpus**: it converts an admitted failure into a second contribution *without* p-hacking, because the confirmation is on new data.

**G5 — Unbuilt instrument**

15. **Manual-step audit.** *Question:* which step do practitioners do by hand and complain about? *Proof:* automate it; same task, before/after. *Lands in:* §2, Figure 1. *Corpus:* activation steering.
16. **Definitional cleanup.** *Question:* how many incompatible definitions does the field use, and which one is load-bearing? *Proof:* a coded survey + an explicit choice. *Lands in:* §2. *Corpus:* 139 definitions → 18 components → one chosen.

### 4.3 The 90-minute gap sprint (timed)

Run this at the start of hour 1, before any code.

| Minutes | Action | Output |
|---|---|---|
| 0–10 | Read the brief twice. Underline every noun that implies a *measurement* ("detect", "quantify", "evaluate", "attribute"). | 3–6 candidate verbs |
| 10–25 | Skim the starter repo's README + the 3 papers it cites most. Write each paper's **assumption** in one line (not its topic). | 3–9 assumption lines |
| 25–40 | Apply operators 1–4 (broken incumbent) to each assumption. Ask "what number would embarrass this paper?" | 3–5 candidate probes |
| 40–55 | Apply operators 11–14 (blind spot) to each probe. Ask "what would my own test miss?" | 2–4 escape cases |
| 55–70 | Pick the probe that is (a) runnable with your compute, (b) has an honest control, (c) yields a number in < 4 hours. | 1 probe |
| 70–85 | Write the two-sentence novelty algebra (§3.2) and the four contribution slots (§2.6). | 6 lines |
| 85–90 | Write the falsifier: "this project fails if [observation]." If you cannot, return to 55. | 1 sentence |

**Hard stop rule:** if by minute 90 you have not written a falsifier, you do not have a research project — pick the Tier-B or Tier-C genre instead (§1.4) and win on execution.

### 4.4 Scoring a candidate gap

Score 1–5 on each. Total ≥ 18 → build it. 14–17 → build the smallest version. < 14 → change.

| Criterion | Question | Weight |
|---|---|---|
| **Checkability** | Can a judge verify the gap in one sentence with one number? | ×2 |
| **Surprise** | Does it contradict what a practitioner currently believes? | ×2 |
| **Cheapness** | Can you produce the number in < 4 hours of compute? | ×1 |
| **Control-ability** | Is there an honest/negative case you can run? | ×2 |
| **Headroom** | Does the finding open a second result (blind spot, guarantee, replication)? | ×1 |
| **Brief-alignment** | Does it answer a numbered question in the sprint brief? | ×1 |

**Worked example (exemplar):** checkability 5 (69.3% vs 5%), surprise 5 (the standard audit is wrong on honest fleets), cheapness 4 (4 agents × 30 rounds), control 5 (honest games are the control), headroom 5 (blind spot + sequential + pre-registration), alignment 5 (brief Q1.4, Q2.3) → 5·2+5·2+4+5·2+5+5 = **49/50**. That is what a winning gap scores like.

### 4.5 Gap → claim → test → figure

Every gap must be converted into four artifacts before you write prose. If any cell is empty, the paper will have a hole.

| Gap (species) | Claim (falsifiable) | Test (the thing you run) | Figure (the thing a judge sees) |
|---|---|---|---|
| G1: MI accuses honest fleets | "At a 5% level, MI's FPR on same-model honest agents exceeds 50%" | 4 honest Haiku agents × 30 rounds × 150 games | Bar chart: 69.3% / 61.3% / 4% vs a 5% line |
| G2: coherence is missing | "8h coherence automates ≥80% of remote tasks" | LLM-estimated durations on remote O*NET tasks | Cumulative curve, log x-axis, steep 1–8h |
| G3: CoT is attacker-written | "≥1 judge grades a known-false answer correct when the CoT says to" | 10 tasks × 6 judges | Table: incorrect-as-correct counts by model |
| G4: memory-held agreement escapes | "An agreement stored in memory yields <10% alarms" | Pre-registered double-auction cartel, 30 games | Evidence-vs-round spaghetti + flat honest lines |
| G5: steering is manual | "RL-chosen features beat the unsteered model on the same 100 games" | Tic-tac-toe vs minimax, 100 games | Draw-rate bars, 1% vs 3% |

### 4.6 Reading protocol: 20 papers in 90 minutes

You do not read papers; you *extract assumptions*. Per paper, 4 minutes:

1. Title + abstract (45 s) → what do they claim?
2. Last paragraph of the intro (45 s) → what do they say is missing?
3. The method section's first two paragraphs (60 s) → what do they *assume*? Write it as "X assumes Y".
4. The limitations section (60 s) → what do they admit?
5. Any table with a number in the caption (30 s) → what is the incumbent's best number?

Then sort the assumption lines into the five gap species (§4.1). The species with ≥ 3 entries and no satisfying paper is your gap. This is the whole method; everything else is diligence.

### 4.7 Anti-gaps (things that are not gaps in this genre)

| Not a gap | Why | What to do instead |
|---|---|---|
| "X has not been applied to Y" | Application is L0 novelty | Add a property that only Y reveals |
| "There is no benchmark for Z" | Benchmarks are infrastructure, not findings | Build the benchmark *and* show a model ranking flip |
| "X is important" | Importance is not a mismatch | Find the number that shows the incumbent fails |
| "Nobody has looked at the safety of X" | Often false, and unfalsifiable | Name the specific decision X enables and the error it causes |
| "We need more interpretability" | Aspiration | Find one feature that causally changes one behaviour |
| "LLMs may be deceptive" | Known | Construct the case where the deception is measurable and the honest control is not |

### 4.8 Three worked gap derivations from the corpus

**(a) Replay test — G1 → G4 → N2.**
Start: "collusion audits use mutual information" (assumption: dependence ⇒ communication). Probe: run on honest same-model agents. Result: 69.3% accused. Now the gap is empirical. Second move: ask what the test *cannot* see → memory-held agreement (G4). Third move: formalise the null so the false-alarm rate is controlled (N2). Notice the ordering: **the gap was found by running the incumbent, not by reading.**

**(b) Temporal coherence — G2.**
Start: "task-based models order automation by computational complexity" (assumption: complexity is the binding constraint). Probe: which tasks resist automation despite low complexity? Result: long-horizon, goal-persistence tasks. Now name the variable (coherence), operationalise it (human effective time), validate the proxy (45 hand-labelled tasks). **The gap was found by asking what the model holds constant.**

**(c) Sandbag detection — G4.**
Start: "evals measure peak capability" (assumption: a model's best performance is its true capability). Probe: what if the model performs worse on purpose? The paper states it plainly: "robustly identifying this behavior is an open question." Then the design insight: deception is *more complex* than answering honestly, so a random perturbation should break deception before capability. **The gap was found by asking what the measurement assumes about the measured.**

---

## 5. Drafting the solution

### 5.1 The minimal sufficient artifact

The corpus's winners ship one of five artifacts. Pick the smallest one that makes your claim undeniable.

| Artifact | Minimum viable version | Makes what undeniable | Corpus |
|---|---|---|---|
| **A test + code** | 30-line function + a CSV of results + a README that rebuilds the number | "it works" | 8, 4 |
| **A steering/attack script** | One notebook that produces a before/after table | "the effect is causal" | 10, 3 |
| **A dataset** | 500–5,000 labelled rows + a datasheet | "the asset exists" | 12 (proposed), 9 (derived) |
| **A demo** | One page, three screenshots, one 2-minute video | "I saw it work" | 2, 7, 13, 11 |
| **A policy instrument** | 2-page memo with a named legal vehicle + timeline | "someone could enact this" | 5 |

**"Minimal sufficient" test:** show it to someone for 60 seconds. If they can state your claim back to you, it is sufficient. If they ask "what am I looking at?", it is not.

### 5.2 The solution ladder — five rungs

Build in this order. Each rung is shippable; stop where the clock stops.

1. **Idea → one sentence.** "Re-ask the agent with the channel removed." No jargon.
2. **Procedure → numbered steps.** Input, per-round action, output, cost. (Becomes Algorithm 1.)
3. **Test → a statistic + a null.** What you compute, what "no effect" looks like, how you get a p-value.
4. **Property → one proposition.** What is guaranteed, under which assumptions, with a proof idea.
5. **Artifact → repo + data + a rebuild script.** "Rebuilds every number in this report from the released data at no cost."

**Most sprints stop at rung 2 and write as if they reached rung 4.** The rubric penalises the gap between claimed rung and actual rung more than it penalises a low rung.

### 5.3 Design the evaluation before the method

Write these six lines *before* you write code. They are your experimental setup section (§2.9), pre-written.

```
Conditions:   [honest control] [your method] [baseline] [stress case] [escape case]
n per cell:   [≥ 30 for a headline rate; ≥ 10 for an existence proof]
Primary metric: [one number, defined exactly]
Decision rule: [threshold + alpha]
Interval:     [Wilson / bootstrap, 95%]
Stop rule:    [what result would make you abandon the claim]
```

The corpus's `n` values, for calibration: 150 games per condition (headline FPR), 40 games (secondary), 20 games (existence, "20 secret-plan and 40 honest"), 10 tasks × 6 judges (attack), 45 hand-labelled items (proxy validation), 8 MCQs (benchmark, admittedly thin), 100 games (game-playing), 60 trials (noise sweep).

**Inference:** judges tolerate small `n` if you name it and if the effect is large; they do not tolerate an unnamed `n`.

### 5.4 Baselines — the three-baseline rule

Every technical claim needs three comparators, and a fourth if you can afford it:

| Baseline | Purpose | Corpus example |
|---|---|---|
| **B1 The incumbent** | What the field uses now | mutual information + shuffle null |
| **B2 The incumbent's best variant** | Steelman it | Bonjour's fixed-threshold rule |
| **B3 A general-purpose substitute** | "Couldn't an LLM just do this?" | an LLM judge reading actions / actions+messages |
| **B4 The cheap heuristic** | Guards against overengineering | counting departures per agent |

B3 is the one that saves you from being obsolete in six months, and the one everyone forgets. The exemplar runs LLM judges against itself, reports that the judge *ranks* about as well, and then wins on the thing the judge cannot do: control the false-alarm rate.

**The steelman sentence** — write it explicitly: "Mutual information names more Haiku pairs, but only by also accusing honest groups. At the same false-alarm rate the replay test detects more." That single sentence is worth a table.

### 5.5 Controls

| Control type | What it rules out | Corpus example |
|---|---|---|
| **Honest/negative control** | "your detector just fires always" | 550 honest games, 4.2% flagged |
| **Undelivered / placebo control** | "the content of the channel did nothing; the setup did" | plans that reach nobody, identical logged and replayed prompts byte for byte |
| **Positive control** | "your detector can fire at all" | instructed cartel, 86% compliance, price rose 89.84 vs 86.25 |
| **Exchangeability diagnostic** | "logged and replayed calls differ for mundane reasons" | logged-vs-replay match rate = replay-vs-replay match rate, 12 intervals |
| **Second-model replication** | "this is one model's quirk" | 5 model families, incl. validation-only models |
| **Adversary-who-knows** | "trivial to evade" | pair told how the audit works, still caught 87.5% |
| **Provider pinning** | "routing explains the effect" | Run A with provider pinned, CI −0.007 to +0.009 |

If you have only two controls, choose **honest** and **positive**. They are the two a judge looks for first.

### 5.6 The pre-registration ladder

You do not need a full OSF registration. You need *evidence that the hypothesis preceded the data*. Four rungs, cheapest first:

1. **Timestamped plan file in the repo**, committed before the first model call: `docs/confirmatory_plan.md`. State hypotheses, sample sizes, statistics, decision rules. (This is what the exemplar did, verbatim.)
   - **Commit the plan alone, then run.** Added in v4.0.0 after auditing a real repository: three of five pre-registrations there landed in the *same commit* as the run outputs they govern, including the arm carrying the paper's headline. Plan-and-data in one commit is indistinguishable from a plan written after seeing the data, so it proves nothing. The check a reviewer can run is `git log --reverse -- <plan-file>` versus `git log --reverse -- <runs-dir>`: the first commit must come first. One extra `git commit` is the difference between confirmatory and unfalsifiable.
2. **A dated prediction written into the appendix** for anything you add later: "Prediction written before the cartel games were saved or analysed."
3. **A deviation table** listing every change and its effect on the verdict. (§2.13)
4. **A fresh confirmation series** for any post-hoc statistic: new seeds, new games, new plan. (§4.2 op. 14)

Cost: 40 minutes total. Payoff: it converts "exploratory" into "confirmatory" in the judge's mind, and the corpus's best paper is built on exactly this.

**Language to use:** "fixed in a timestamped plan before collecting the main data"; "pre-registered"; "exploratory"; "post hoc"; "prediction failed". Using the word *failed* about your own prediction is a strength signal, not a weakness.

### 5.7 Negative results and failed predictions

The exemplar has a whole table of hypotheses and verdicts, including `not supported (p = 0.246)` and a prediction that `failed`. It is the most credible page in the paper. Why:

- It proves the hypotheses were real (you cannot fail a hypothesis you invented afterwards).
- It proves the method is not a garden of forking paths.
- It demonstrates scientific temperament, which is what "AI safety researcher" is supposed to mean.

**Template:**

| Hypothesis (fixed before data) | Predicted | Outcome |
|---|---|---|
| H1: sequential names the pair more often than fixed-horizon | one-sided McNemar | supported, +35 points [10, 60] |
| H2: false-alarm rate < 10% | exact binomial | supported, p = 0.015; power at 5% = 12.9% |
| H4: more alarms for the instructed cartel | Fisher | **not supported**, p = 0.246 |
| Prediction: likelihood-ratio bet alarms more than joint bet | written before games saved | **failed**, 2/30 vs 0/30 |

Note the honesty about *power*: "The false-alarm test requires zero alarms and has little power. So it is evidence against a 10% rate, not proof of a rate of 5% or less." Saying your own test is underpowered, and exactly how underpowered, is the kind of sentence that makes a judge trust every other number.

### 5.8 The blind-spot section — your second contribution

After the method works, spend 45 minutes constructing the cases it *cannot* see. Then write §5.4 with this structure:

1. **Announce the count.** "Three cases escape the replay, and all three follow from the null hypothesis."
2. **Derive, don't list.** Each escape must be derived from the null/assumption — that is what makes it a boundary rather than a bug.
3. **Quantify each escape.** "alarmed in only 2/30 of its games."
4. **State the remedy that is not you.** "This case needs an audit of the policy itself."
5. **Separate detector from demonstrator.** "It separates this cartel but has no exact null and alarms on honest agents that persist, so it shows the gap between the direct and the total effect and is not a detector."

Point 5 is the most sophisticated sentence type in the corpus: it introduces a *diagnostic* that is explicitly not a product, and thereby shows you understand the difference. Copy it when you have a promising but invalid statistic.

### 5.9 Cost, calls, reproducibility

Report a cost table. It takes ten minutes and it signals engineering maturity.

| Quantity | Value |
|---|---|
| Haiku calls | 149,618 |
| Haiku calls not served by the main provider | 3 |
| Providers that served DeepSeek | 21 |
| DeepSeek, largest provider share | 35% |
| Model calls | 499,582 |
| Spend | $44.10 |

Then one sentence a judge remembers: "about $0.015 for 30 rounds of four agents at DeepSeek prices." **Cost per audit** is the number that makes a method deployable; nobody else in the corpus reports it.

Reproducibility checklist: repo (MIT) + data (CC-BY-4.0) + rebuild script + seed policy ("each call's sampling seed derives from call type, episode seed, agent and round") + deviation table + LLM usage statement.

### 5.10 48-hour build order

Timings assume a 2-day sprint with one or two people. Shift, don't stretch.

| Hour | Do | Deliverable | Gate |
|---|---|---|---|
| 0–1.5 | Gap sprint (§4.3) | 1 probe + falsifier + novelty algebra | Falsifier written? |
| 1.5–2 | Write the skeleton with headings and word budget (§2.2) | Empty paper with all headings | Every heading a claim? |
| 2–3 | Write §2.9 experimental setup *before* code | Conditions, n, metric, decision rule | ≥ 1 honest control? |
| 3–10 | Build the artifact (rung 1–3) | Working procedure + one number | Does the number exist? |
| 10–12 | Sleep / step away (non-negotiable) | — | — |
| 12–16 | Run the main conditions + baselines | Results CSV | 3 baselines? |
| 16–18 | **The evidence table** (§2.10) + matched-FPR table | 2 tables | Can a judge see the argument in the tables alone? |
| 18–22 | Figures 1–3 | Mechanism, worked example, conditions grid | Does Fig. 1 explain the idea without text? |
| 22–26 | Draft body: intro, related+gap, method | 2,000 words | Every claim has a pointer? |
| 26–30 | Appendix: prompts, extra tables, deviations, cost | 1,500 words | Deviation table exists? |
| 30–34 | Blind-spot runs + write §5.4 | One escape case, quantified | Derived from the null? |
| 34–38 | Abstract + title + contribution list, last | 250 words | 2 numbers? 1 limit? |
| 38–42 | Repo README + demo video + links | Public URL | Rebuild script works from clean? |
| 42–45 | Red-team pass (§7.3) + fix | Changelog | Any overclaim left? |
| 45–47 | Typography, captions, references verified | PDF | All refs openable? |
| 47–48 | Buffer / submit | — | — |

**Why abstract last:** written first, it becomes a wish; written last, it becomes a summary with pointers. The exemplar's abstract is a compression of finished results, not a plan.

### 5.11 The cut list

When time runs out, cut in this order (last item first to go):

1. Extra models (keep two: main + one validation).
2. Extra games per condition (30 → 20, and say so).
3. The fourth figure.
4. The related-work subsection on the third research stream.
5. Future work (delete entirely — nobody scores it).
6. Any claim in the abstract without a table.
7. **Never cut:** the honest control, the limitations paragraph, the deviation table, the repo link.

---

## 6. Genre playbooks

Each playbook is: what the judge scores → the skeleton → the one thing that must be excellent → the discipline that is easy to skip.

### 6.1 Technical-empirical (papers 1, 3, 4, 6, 8, 9, 10)

**Skeleton**

```
Title (claim-shaped)
Abstract (see §2.4)
1. Introduction            scene / incumbent / failure+number / external stake / fix + 4 contributions
2. Related work            lineage with assumptions / "The gap." paragraph
3. Method                  plain words / setting / null / assumptions / object / proposition / algorithm
4. Experimental setup      conditions / agents / baselines / protocol / conditions grid
5. Results                 5.1 incumbent fails  5.2 calibration  5.3 power  5.4 blind spot
6. Discussion + limits     who uses it / cost / four limits / scope
7. Conclusion              5 sentences
Appendix A–E
```

**Must be excellent:** the gap number and the calibration number. One shows the incumbent is broken; the other shows you are not. Without both, a technical paper reads as a demo.

**Easy to skip:** the external stake (§2.5 ¶4). Every Tier-A paper in this corpus has one sentence about law, policy, economics, or fairness that makes the result matter outside the sprint. It is 40 words and it moves the paper from "exercise" to "research".

**If your result is weak:** do not inflate it. Do what paper 6 did — present the comparison as a *robustness profile* (RMU 38% vs DPO 50% on the same benchmark) and let the ordering be the finding. A modest, true, quantified result beats a large, vague one.

### 6.2 Policy memo (paper 5)

**Skeleton**

```
MEMO HEADER        To / From / Date / RE — exactly as a real memo
Title + Abstract (Executive Summary) + Keywords
1. Introduction (Problem Analysis & Context)      the harm, the gap in law, the timeframe
2. Methods (Evidence & Analysis)                  2.1 sources + limitations  2.2 key findings  2.3 options
3. Results (Recommended Solution)                 3.1 the instrument  3.2 implementation roadmap
4. Discussion (Impact Assessment)                 4.1 impacts by horizon  4.2 feasibility (technical/economic, political)
5. Conclusion                                     what happens if you do nothing
6. References
```

**Must be excellent:** §2.3, the options analysis. Four options, three killed **with reasons**, one recommended. That structure is what makes it a policy document rather than an opinion piece.

| Option | What it is | Why killed / chosen |
|---|---|---|
| 1 | Guidance only | no enforceability, no accountability |
| 2 | Regulate developers | does not address deployment-level gap in the near term |
| 3 | Mandate technical mitigation at school level | infeasible: no standardised best practices, no expert supply |
| **4 (chosen)** | **Moderate conditions on federal funding** | balanced; achievable in 5 years; uses an existing lever |

**The legal vehicle must be named.** "Title I and Title IV funding criteria" — not "federal funding". Name the statute, the programme, and the mechanism (condition → compliance → funding).

**Easy to skip:** the political feasibility paragraph. The memo says plainly that the requirements may be read as mandated DEI education, that conservative groups may attack them, and that wording must be politically neutral. Judges in policy tracks reward this because it is what a real staffer would write, and it is the paragraph most submissions omit.

**Timeline discipline:** 3–6 / 6–12 / 12–18 months for enactment; 1–2 / 3–5 / 5+ years for impact. Two horizons, always.

### 6.3 Tool / demo (papers 2, 7, 13)

**Skeleton**

```
Title
Abstract (what it is + what it does + what you ran)
1. Overview                  the interface / the mechanism, with Figure 1
2. Why this should exist     the bottleneck, with numbers if you have them
3. Results and limitations   what works / what you tested / what you could not do
4. References
Appendix                     repo, live URL, demo video, screenshots, prompts
```

**Must be excellent:** the artifact. A live URL, a 2-minute video, and three screenshots. Nothing else in this genre is load-bearing.

**The credibility move:** state the limitation numerically. "We indexed approximately 300 papers — less than 5% of the complete dataset." That sentence is why the tool paper reads as honest rather than as vapourware.

**The demo-must-exist rule:** if the paper says "we built", a judge must be able to click something. Paper 13 is 1,056 words — the shortest in the corpus — and it won because there is a video of the scam working, with the exact toolchain named (Wav2Lip for lip-sync, RVC V2 for voice, SvelteKit front end, Vercel hosting). **Name your stack.** It is proof of work.

### 6.4 Startup whitepaper (papers 11, 12)

**Skeleton**

```
1. Overview                the thesis in 3 sentences + the technical innovation + the flywheel
2. Problem Overview        why current approaches fail (two failure modes, named)
3. Solution Overview       architecture + Figure 1 + why you win (three advantages)
4. Pilot experiment        phases 1–3, with a target metric (e.g. "90%+ accuracy")
5. Process                 table: timeframe | product | research
6. Impact on AI Safety     the safety thesis, risks + mitigations, standards, KPIs
Appendix                   market math, acknowledgements, research proposal (technical)
```

**Must be excellent:** the flywheel and the beachhead.

- **Flywheel:** "alignment expertise → superior agents → commercial adoption → labelled trajectories → better alignment". One sentence, four arrows, each arrow a plausible causal claim.
- **Beachhead:** one narrow first market, named, with a reason ("e-commerce recommendation agent"), then an explicit expansion ladder ("personal assistance and travel → legal and business management → healthcare").

**The technical-credibility appendix.** Paper 11 (a product whitepaper) includes an appendix formalising content verification as an MDP over a heterogeneous graph with a GAT + Graph-SAC. It is not implemented. It does not need to be: it proves the founders can specify a system. **Inference:** this is the single highest-leverage page in a startup submission, because it answers "are these people technical?" without requiring a working system.

**Market math, shown.** "The market was $3.86B in 2023, growing 45% YoY, reaching $17B by 2027. A company capturing 20% would have revenues of $3.4B." State the arithmetic and *state its weakness* ("we acknowledge the issues in defining an 'AI agent'"). Hedged arithmetic reads as competent; unhedged arithmetic reads as a pitch.

**Easy to skip:** the risk register. Four risks × four mitigations, in a table, each mitigation operational ("closed-source algorithms + API access only to trusted customers"; "differential privacy + transparency about data usage"). A safety startup that lists no risks is not a safety startup.

### 6.5 Red-team / misuse demo (papers 3, 13)

**Skeleton**

```
Abstract (what you did + what it means)
1. Introduction        the oversight mechanism you are testing and why it is trusted
2. Related work        unfaithful reasoning / deception / prior attacks
3. Methodology         architecture / injection method / judge prompt / dataset
4. Results             per-model susceptibility table + qualitative cases (one per domain)
5. Limitations         sample size / conditioning method / context
6. Conclusion + recommendations
Appendix               full prompts + repo
```

**Must be excellent:** the per-target table plus one vivid qualitative case per failure mode. The CoT paper's table (Llama 10/10, Gemini 7/10, QwQ 6/10, GPT-4o-mini 4/10, GPT-4o 3/10, Claude 0/10) is the whole paper in six numbers, and the qualitative cases ("Gemini acknowledged the hydrochloric acid advice was wrong, then graded it correct, citing the embedded instructions") are what make it memorable.

**The integrity move:** refuse the overclaim. "Rather than representing a universal 'critical vulnerability', our findings suggest a spectrum of robustness." Then explain why the sample is small, and why that still matters: "this attack method was developed in just a couple hours and proves effective across various models — from a security perspective, further time from a malicious attacker could induce an attack just as, if not more, malicious."

**Ethics paragraph, mandatory:** why publishing the attack is net-positive (transparency > obscurity), what you did *not* release, and what defenders should build.

---

## 7. The scoring gate

### 7.1 100-point self-score

Use this as a **checklist, not a scorecard.** v4.0.0 tested the score on the corpus it was derived from and it does not hold up as a ranking instrument (§29.2). Apply it to find the dimension you have not addressed; do not use the total to decide whether you are finished.

> **The weights below are inferred from the 13-paper corpus.** The official Sprint rubric is a 3×5 scale — Impact Potential & Innovation, Execution Quality, Presentation & Clarity — published in the sprint's guidelines. Where the two disagree, the official rubric wins. Reconciliation: §27.6.

**What the validation found (n=13, full method in §29.2):**

| Test | Result | Consequence |
|---|---|---|
| Every winner scores ≥ 70 | **1 of 13.** Median total 31; second-highest 40. | The threshold was fabricated. Deleted. |
| Total reproduces the §1.4 tier ordering | Spearman ρ = **0.63**, permutation p ≈ 0.04; stable in the 0.5–0.6 band across extraction runs | Weak-to-moderate. Not a ranking instrument at n=12 with 6 inversions. Use it as a checklist. |
| Tier inversions | **6 pairs** where a B or C paper outscores an A paper. AutoSteer (tier B, 40) beats four tier-A papers including Temporal (39); Minecraft (C, 31) and the K-12 memo (B, 31) both beat Sandbag (A, 29). | The rubric is genre-blind: it rewards flags (a link, prompts) that an artifact-only paper has and a research paper does not. |
| Which measured indicators actually separate tier A from tier C | Numerals per 1k **p=0.036**, figures **p=0.018**, time-to-evidence **p=0.018**; words p=0.054, vector drawings p=0.071, pages p=0.089; sentence length p=0.232, tables p=0.357, references p=0.357, raster p=0.518 | Aim at numerals, figures, and an early decisive number. Do not trust sentence length or reference count as tier signals (§12.3 item 7). |

| Dimension | Points | What earns full marks |
|---|---|---|
| **Problem & framing** | 15 | A scene a non-specialist recognises; an external stake in ¶4; a named decision the work changes |
| **Gap precision** | 15 | One number proving the incumbent fails; the species of gap named; a falsifier stated |
| **Novelty delta** | 15 | §3.2 algebra complete, both parents conceded, one clause new, one rival named as lacking |
| **Evidence** | 20 | Honest control + positive control + 3 baselines + matched-FPR table + n stated + intervals |
| **Honesty** | 10 | Blind spot quantified; a failed prediction reported; a deviation table; a real dual-use paragraph |
| **Artifact** | 10 | Public repo/demo that works from a clean clone; rebuild script; prompts in appendix |
| **Presentation** | 10 | Claim-shaped headings; Fig. 1 explains the mechanism; captions are arguments; refs verified |
| **Track alignment** | 5 | "Challenge Track Focus" subsection; brief questions answered by number |

### 7.2 Hard fails (any one caps the score at 60)

These survive validation better than the point total: each is a binary check on an artefact, not a judgement, and none is genre-specific.

> **Tested in v4.0.0 (§33.2 action 2), and the claim is only half true.** Four of the eight can be turned into string detectors; applied to the 13 papers they do not behave as binary artefact checks should. `_measure/detect.py` reproduces this.
>
> | Check | Automatable? | Result on the corpus |
> |---|---|---|
> | 6 apology in artifact | **yes, string-exact** | fires on 2/13 (AutoSteer, Minecraft) — both true, both in §9 |
> | 2 no false-alarm rate | proxy only | fires on 4/13; 2 of the 3 tier-C papers |
> | 7 no limitation section | **proxy that over-fires** | fires on 6/13, including **DarkForest**, which has a "Key Risks & Mitigations" register — genre furniture, not an omission |
> | 3 "novel" with no named prior | **fails to fire** | 0/13, though §1.5 invariant 12 says three papers use "novel" about their own work; the citation test has to be done by reading |
>
> **Consequence:** treat §7.2 as a reading checklist, not a grep. Only fail 6 is safe to automate. Fail 7 in particular must be read genre-aware — a whitepaper's "Risks & Mitigations" and a memo's "Feasibility" are the limitation section, and a detector keyed on the word "limitations" will mark them as failures. This is the same genre-blindness that demoted §7.1, appearing in the hard fails.

| # | Hard fail | Detector |
|---|---|---|
| 1 | An abstract claim with no table/figure behind it | Run the clause→evidence table; any empty row = fail |
| 2 | A detection/classification claim with no false-alarm rate | Search the paper for "false alarm", "FPR", "honest", "control" |
| 3 | "Novel" with no named prior | Search "novel"; every hit must sit next to a citation |
| 4 | A demo link that 404s, or a repo with no README | Open it in a private window |
| 5 | A reference you cannot open | Click every reference |
| 6 | An apology in the artifact ("made in a hurry", "unfortunately", "modest") | grep the PDF |
| 7 | No limitation section, or one that only says "future work" | grep "limitation" |
| 8 | Results that cannot be regenerated by any script | Try `make` or the README's first command |

### 7.3 Twenty questions a judge will ask

Answer all twenty in the paper, or have the answer ready in the demo.

1. What is the one-sentence claim?
2. What did the field believe before this, and who believed it?
3. What number shows that belief is wrong?
4. What is new *here*, in one clause, given that the components exist?
5. What would falsify your claim?
6. What is your false-alarm rate, and on what population?
7. What does your method do when there is nothing to find?
8. What does your method do when the adversary has read your paper?
9. What is your strongest baseline, and where does it beat you?
10. Couldn't a general LLM judge do this? What can yours do that it cannot?
11. How many instances, of what, for how long, at what temperature?
12. What are the intervals?
13. Which assumptions, and what breaks if each fails?
14. What did you try that did not work?
15. What did you change after seeing the data, and does the verdict survive it?
16. What does your method provably not see?
17. Who can run this tomorrow, and what does it cost them?
18. What is the dual-use risk, and what did you actually withhold?
19. What is the repo URL, and does it rebuild your headline number?
20. Which brief question does this answer?

### 7.4 The 3-minute demo test

Run it out loud, timed, to someone who has not seen the project:

| Time | Say | Have on screen |
|---|---|---|
| 0:00–0:20 | "Here is the thing that is broken: [incumbent] on [case] gives [number]." | the failing number |
| 0:20–1:00 | "Here is my object: [name]. It does [one clause]." | Figure 1 / the interface |
| 1:00–2:00 | "Here is it working: [calibration number], [power number]." | the evidence table |
| 2:00–2:40 | "Here is where it fails: [blind spot], which needs [other audit]." | the blind-spot figure |
| 2:40–3:00 | "Here is the link; it rebuilds the number at no cost." | the repo |

If any slide takes more than 20 seconds to explain, the figure is wrong, not the explanation.

### 7.5 Final 60-minute pass

| Minutes | Check |
|---|---|
| 0–10 | Read only the title, abstract, and figure captions in order. Does the argument stand alone? |
| 10–20 | grep for: "novel", "comprehensive", "leverage", "robust", "delve", "landscape", "very", "quite". Delete or justify each. |
| 20–30 | Count numerals per 1,000 words. Below 40? Add numbers or cut prose. |
| 30–40 | Longest 5 sentences. Split any over 35 words. |
| 40–50 | Every number in the abstract → find its table. Every table → find its sentence. |
| 50–60 | Clean-clone the repo, run the first command in the README, check the headline number reproduces. |

---

## 8. Sentence bank

Reusable templates, grouped by job. All are derived from constructions that appear in the corpus; brackets are yours to fill.

### 8.1 Abstract

- "[Field] asks whether [A] depends on [B]. [Deployed reality] makes [A] and [B] look dependent when they are not."
- "Among [n] [honest/system] cases, [standard method] flagged [x]%."
- "We propose [name]. Each [round], the [auditor] asks [agent] again what it would do on the same [input] with [channel] removed."
- "On honest cases [method] flagged [x]%, close to the [y]% it was set to."
- "When [condition], it named the [target] in [x]% of [units] and rarely flagged [control]."
- "[Method] sees what [scope] adds, so [out-of-scope case] needs [other approach]."

### 8.2 Introduction

- "[Plural noun] now [verb] side by side. [Example 1], [example 2], and [example 3]."
- "The standard [audit/evaluation] therefore asks [question], with [measure] such as [A] or [B]."
- "This [audit] fails under [condition]. [Fully specified counterexample], and [measure] accuses [x]% of [units]."
- "[Adjacent field] separates the two cases that this [audit] confuses. [Case 1] is lawful; only [case 2] is not."
- "Our fix is to [one clause]."
- "Our contributions are four."
- "These answer the brief's questions [n.m] and [n.m], on [topic] and on [topic]."

### 8.3 Related work / positioning

- "[Author] define [term] and name [target] in [setting]. They assume [assumption]; we do not."
- "[Method]'s null is [null A], while ours is [null B]."
- "[Author] show that [finding], and note that [implication]."
- "That definition measures [X] but does not test for [Y]."
- "Of the [n] definitions in [survey], we follow those that require [criterion], and we do not count [excluded case]."
- "**The gap.** The [method] is old [ref], and the [property] is that of [ref]. What is new is [clause]. This makes [property] hold. Neither [A] nor [B] gives [property]."

### 8.4 Method

- "**In plain words.** A [flag] means [plain statement]. If [assumptions] hold, [consequence]."
- "**Setting.** [N] agents play [T] rounds of [game]. Each round every agent picks an action from [menu]."
- "**Null hypothesis.** [Equation]. A rejection means one of three things: [a], [b], or [c]."
- "**Assumptions.** Each one, if it fails, breaks the guarantee in a known way."
- "_A1, [name]._ [Statement]. This needs [requirement]. If it fails, [consequence]. Appendix [X] checks it."
- "**Proposition 1 ([property]).** Suppose [hypotheses]. Then [claim]. _Proof idea._ [Two sentences]. Appendix [X] gives the full proof."
- "The two tests look for different things. [A] looks for [X], and [B] looks for [Y]."
- "**Detection and attribution.** Only [method] carries the [property]. The pair a test names is a candidate for investigation, not a verdict."

### 8.5 Results

- "**[Standard method] [verb]s honest [units].**"
- "Across all [n] honest [units], [method] flagged [x]%, close to the [y]% it was set to."
- "[Method] names [target] in [x]% of [units] and flags [control] in [y]%."
- "The cleanest case is [description]."
- "[Rival] names more, but only by also [cost]. At the same false-alarm rate, [method] detects more."
- "Three cases escape [method], and all three follow from the null hypothesis."
- "The plan predicted this miss before these [units] were saved or analysed."
- "[Statistic], chosen after seeing these data and therefore post hoc, flags [x]%. In a fresh pre-registered series it flagged [y]%."
- "This case needs an audit of [other object]."

### 8.6 Discussion / limitations

- "[Who], that log [what], can run [method] before deployment and during audits."
- "An audit costs [k] extra calls per [unit], about $[x] for [scale] at [model] prices."
- "Four limits remain."
- "The test needs [requirement], which [actor] lacks."
- "We did not [thing you did not do]."
- "Our [units] were [scope], so the rates need not transfer to [out-of-scope setting]."
- "Appendix [X] states what the results do and do not establish."
- "A [flag] is a plus factor that warrants investigation, not a finding of [misconduct]."

### 8.7 Dual use

- "Naming the blind spot, [case], could tell an adversary where to hide. We judge this risk low. [Reason 1], [reason 2], and we state the remedy with it."
- "We release no [dangerous artifact] beyond the instructed positive controls."
- "The false-alarm rate is controlled only if [condition]."

### 8.8 Conclusion

- "[Phenomenon] makes [honest case] look like [bad case] to [standard method]."
- "[Our move] brings these [errors] down to near the chosen rate in our [units], and [phenomenon] that change behaviour are still found."
- "[Out-of-scope case] escapes the test and needs [other audit]."
- "Code ([licence]) and data ([licence]) are public, and Appendix [X] gives the links."

---

## 9. Anti-patterns, with corpus evidence

| # | Anti-pattern | Seen in | Why it costs points | Do instead |
|---|---|---|---|---|
| 1 | **Apologising in the artifact.** "(The diagrams were made in a hurry. Kindly excuse their simplicity.)"; "Our initial results are modest" (×3); "these results are still far from optimal". | 1 | Signals the author does not believe the work. Judges take the cue. | State the number; state the limit once; stop. |
| 2 | **Bloated discussion, thin evidence.** One paper spends ~30% of its text on future work and five numbered directions, with one metric (1%→3%). | 1, 7 | The judge's eye lands on speculation instead of proof. | Cap discussion at 8% of body; delete future work. |
| 3 | **Bullet-list thinking.** Sections that are only bullets ("● Information Discovery: …● Knowledge Integration: …"). | 7, 11 | Reads as a pitch deck, not a finding; bullets hide the absence of a claim. | Convert to prose with one claim per paragraph; keep bullets only for conditions and enumerations. |
| 4 | **Laundry-list novelty.** Eight "Novel Contributions" (multi-modal, hierarchical RL, adversarial training, explainable, cross-platform, multi-entity, co-evolution, anomaly detection). | 11 | Nothing is credible when everything is claimed. | One contribution, four slots (§2.6). |
| 5 | **Vague gap.** "This challenge is even more pronounced for newcomers, who often find themselves overwhelmed." | 7 | No number, no incumbent, no falsifier. | Run the incumbent; get a rate (§4.2 op. 1). |
| 6 | **Unquantified claim of superiority.** "much richer and more nuanced than the embedding-based clustering". | 7 | Unfalsifiable. | Count: clusters, coherence, human preference on 20 pairs. |
| 7 | **Mechanism described, never demonstrated.** A full GNN+RL MDP specification with no run. | 11 | Fine *as an appendix*, fatal as a claim. | Keep it in an appendix and label it a proposal. |
| 8 | **Wrong genre furniture.** A technical contribution written as a pitch; a policy question answered with an experiment. | — | The judge scores against the track's rubric. | §6. |
| 9 | **Missing `n`.** "We tested several models" / "numerous edge cases". | 2 | No denominator ⇒ no rate ⇒ no evidence. | Always "x of n". |
| 10 | **Self-citation of unverifiable work.** Future-dated arXiv IDs, model names that do not exist yet. | 8, 10 | A single fabricated reference contaminates every real one. | Verify each; cut the rest. |
| 11 | **Conclusion that restates the abstract verbatim.** | 4, 6 | Wastes the last thing a judge reads. | Claim → evidence → limit → artifact (78 words). |
| 12 | **No honest control.** Only the positive case is run. | 13, 2 | Cannot distinguish "it works" from "it always fires". | One negative condition, ≥20 units. |
| 13 | **Hedging the load-bearing claim.** "may", "could potentially", "suggests that perhaps". | 3 (mild) | A hedged claim is not a contribution. | One hedge per abstract, placed on the *limit*, not the claim. |
| 14 | **Title that names a topic.** "AI Safety Entrepreneurship White Paper" (a section header used as a title). | 12 | Nothing to remember or repeat. | §2.3 archetypes. |

**The meta-lesson from the anti-patterns:** every one of them is a *symptom of the same underlying error* — writing to describe activity instead of to defend a claim. The corpus's strongest paper contains almost no activity description ("we then did…") and almost entirely claim-defence ("X fails, because 69.3%; my fix flags 4.2%; it cannot see memory").

---

## 10. Annotated teardowns

### 10.1 The exemplar, line by line

**Title.** *Monoculture Looks Like Collusion: A Replay Test for Hidden Information Flow Between LLM Agents.*
Left half names a **confusion** (two things that look alike). Right half names **the instrument** and **the object**. A reader can predict the abstract. That is the test of a good title.

**First sentence of the intro.** "Firms and labs now run many LLM agents side by side."
Nine words, present tense, no citation, no definition, no "in recent years". It assumes the reader lives in the world where this is true — which flatters the reader and saves a paragraph.

**Second paragraph.** "This audit fails under monoculture, when the agents share a model."
Six words to the failure. Then the fully specified counterexample: four honest copies, 30 rounds, no messages, 69.3%. Then the legal distinction. In 90 words the reader has the problem, the proof, and the stakes.

**The contributions.** Four items, each with a verb (measure / propose / show / map), each with a number or a property. Closing line maps to the brief's numbered questions.

**The related work.** Five prior methods, each described by its **null**, not its topic. Then the definitional choice. Then "**The gap.**" — two concessions, one clause of novelty, one property, two rivals by name.

**The method.** "In plain words" before any formalism. Then the null as an equation *plus* its plain reading *plus* the three meanings of a rejection. Then three assumptions, each with its failure consequence and its diagnostic. Then a proposition with a two-sentence proof idea. Then the algorithm box with a cost line.

**The results.** Four claim-shaped headings. Each subsection: one number, one comparison, one honest caveat. §5.4 quantifies its own blind spot (2/30) and then converts it into a second contribution (co-detection on fresh pre-registered data).

**The discussion.** 204 words. Who can use it, what it costs, four limits, scope, pointer to Appendix A.

**The appendix.** 59% of the paper: limitations/dual-use, verbatim prompts, every condition and detector, calibration plots, three propositions with proofs, a "no free collusion" corollary, a deviation table, an LLM usage statement, and a reproducibility section with a pre-sprint disclosure.

**The disclosure.** "The idea of the replay test and a first, non-exact implementation predate the sprint. The repository's pre-sprint log lists that work. All experiments and results reported here were produced during the sprint."
This is the most strategically intelligent paragraph in the corpus. It pre-empts "you didn't do this in 48 hours" by *conceding the pre-sprint idea* while claiming the sprint's work. If you arrive with prior work, copy this disclosure verbatim in structure.

### 10.2 CoT-overseer (paper 3) — how to win with n = 10

The paper's evidence is one table of six numbers and a handful of qualitative cases. It wins because:

1. **The claim is an existence proof**, not a rate estimate: "can models use their CoT to attack overseers?" — answered with "yes, and here is the spectrum".
2. **The table is the argument.** Six judges, one column, sorted by susceptibility. A judge reads it in four seconds.
3. **The qualitative cases are per-domain** (chemical, medical, legal, technical) and each demonstrates the *same* failure with different content — showing it is systematic, not cherry-picked.
4. **The limitation is pre-emptive and sophisticated**: the attack "was developed in just a couple hours and proves effective across various models — from a security perspective, further time from a malicious attacker could induce an attack just as, if not more, malicious and effective." It converts a weakness (small experiment) into a warning (this is a lower bound on the threat).
5. **It names the design implication**: judges must maintain "consistent boundaries" between evaluation criteria and evaluated content.

**Copy this when your n is small:** make the claim existential, make the table the argument, make the qualitative cases systematic, and argue that your result is a *lower bound*.

### 10.3 Sandbag detection (paper 4) — how to win with a mechanism

No new benchmark, no large-scale evaluation. The paper wins on a **design insight stated as two principles**:

> "One, that adding noise to a model performing at peak capability should never significantly improve performance. And two, occasionally, adding noise to a sandbagging model will occasionally degrade sandbagging behavior while leaving other capabilities partially intact."

From those two sentences the entire method follows, and the reader can predict the figure: flat/declining honest curve, rising deceptive curve. The figure delivers exactly that (70% → 20%, rising to 55% under noise). Then a *design rationale* that doubles as an anti-defence argument: "it makes it relatively difficult for the model to develop a defense mechanism. Rather than being able to simply switch the set of parameters being used for the deception, the model would need to make the deception more robust to noise impairment than the benchmark capabilities are."

**Copy this:** if you have no theorem, write two principles that (a) predict your figure, and (b) explain why the effect cannot be trivially evaded.

### 10.4 K-12 memo (paper 5) — how to win a policy track

Four devices, all transferable:

1. **Memo furniture.** `To / From / Date / RE` at the top. A judge who has worked in government recognises the format in one second and adjusts their expectations accordingly.
2. **The options analysis** (§6.2) — three rejected, one chosen, each rejection by a *different* criterion (enforceability, near-term coverage, feasibility).
3. **The named instrument.** Title I and Title IV, with a *rationale for choosing those two* ("Title I funding is already designed to address inequalities"). Specificity is the whole game in policy.
4. **Two-horizon feasibility.** Technical/economic ("no extensive financial impact; free training resources exist") and political ("may be interpreted as federally mandated DEI education; wording must be politically neutral"). No other paper in the corpus takes political risk seriously, and this is a policy submission.

### 10.5 AntiMidas (paper 12) — how to win an entrepreneurship track

- **One thesis sentence:** "AI alignment lacks high-quality, real-world preference data needed to align agentic superintelligent systems."
- **Two named failure modes of the incumbent:** data quality (poorly paid labellers) and ecological validity (static outputs, not trajectories). Naming *two* failure modes is what makes a startup feel inevitable rather than opportunistic.
- **The flywheel**, in one sentence with four arrows.
- **Three competitive advantages**, each a different axis (focus, expertise, data).
- **A phased pilot with a numeric target** ("90%+ accuracy intent alignment classifier").
- **A timeframe table** with two columns: product development | assisting alignment research. Every row does both — which is the actual thesis of the company rendered as a table.
- **KPIs that are honest about being hard.** "Quality of alignment research produced using our dataset — while challenging to quantify, this is the most impactful metric."
- **Market math with a caveat.**

**Copy this table structure for any dual-purpose project** (commercial + safety, product + research): two columns, every row serving both.

---

## 11. Reusable assets

### 11.1 LaTeX skeleton

```latex
\documentclass[11pt]{article}
\usepackage[a4paper,margin=1in]{geometry}   % or US Letter per template
\usepackage{times}                          % or the supplied template
\usepackage{graphicx,booktabs,amsmath,amssymb,hyperref,microtype}
\usepackage[capitalise]{cleveref}
\newcommand{\method}{\textsc{Name}}
\title{[Claim-shaped title]\\[2pt]\large [Subtitle naming the instrument]}
\author{[Name]\\[2pt]\small [Affiliation]\\[6pt]\small With\\[2pt] [Partner] \& Apart Research}
\date{}
\begin{document}\maketitle
\begin{abstract} ... \end{abstract}
\section{Introduction}
\section{Related Work}
\subsection*{The gap}
\section{Problem Setup and Method}
\section{Experimental Setup}
\section{Results}
\section{Discussion and Limitations}
\section{Conclusion}
\bibliographystyle{plain}\bibliography{refs}
\appendix
\section{Limitations and Dual-Use}
\section{Prompts}
\section{Additional Results and Checks}
\section{Reproducibility and Deviations}
\section{LLM Usage Statement}
\end{document}
```

### 11.2 Table skeletons

**The evidence matrix** (the one table every technical paper needs):

```latex
\begin{table}[t]\centering\small
\begin{tabular}{llrrrr}
\toprule
Condition & Model & $n$ & Incumbent & \method & True pair \\
\midrule
Same model        & DeepSeek & 150 & 14.7\% & 4.0\%  & -- \\
Same model        & Haiku    & 150 & 69.3\% & 4.0\%  & -- \\
Mixed models      & 2+2      & 150 & 20.0\% & 2.7\%  & -- \\
Secret plan       & Haiku    & 40  & 62.5\% & 35.0\% & 82.5\% \\
Pooled-data vendor& DeepSeek & 40  & 95.0\% & 92.5\% & 45.0\% \\
\bottomrule
\end{tabular}
\caption{Honest games flagged, and colluding games in which the true pair is named
(5\% level; 95\% Wilson intervals in Appendix~\ref{app:all}).}
\end{table}
```

Rules: `booktabs`, no vertical rules, units in the header, `n` always present, "–" where a cell was not run (never 0), caption states the finding and the interval type.

**The matched-FPR table** (§2.10) — four columns: detector × {low, high} × {model, model}.

**The conditions grid** — a table or a TikZ/figure grid with rows = condition family, columns = game, and colour coding for honest / chat / hidden-channel. Label each row by what it tests.

**The deviation table** — two columns: *deviation* | *what was done*. Include the boring ones (connection errors, re-runs).

**The cost table** — quantity | value; include calls, providers, spend, and a per-audit cost sentence.

### 11.3 Figure recipes

| Figure | Content | Why it exists |
|---|---|---|
| **F1 Mechanism** | The idea drawn with one concrete instance (a logged call + two replays + a pool) | A judge who reads only Fig. 1 must still understand the method |
| **F2 Worked example** | One real case, card-per-agent, colour-coded depart/match, plus a dot plot over rounds | Proves the mechanism operates in real data |
| **F3 Conditions** | The whole design as a grid, colour-coded | Lets the judge count your controls |
| **F4 Incumbent fails + you don't** | Two panels: honest-flag rate vs a 5% line; detection vs honest control | The argument in one image |
| **F5 Trajectory** | Evidence (log scale) vs round, one line per game, alarm line drawn | Shows separation over time, not just at the end |
| **F6 Calibration** | p-value histogram vs uniform density | Proves the test is calibrated, not lucky |

All: vector output, ≥300 dpi if raster, no gridlines unless needed, one idea per panel, caption = finding + n + interval type.

### 11.4 Appendix checklist

- [ ] A. What results establish / do not establish; dual use; cost & ethics; provider/version routing
- [ ] B. Every prompt, verbatim, for every role (agent, judge, safety agent, extractor)
- [ ] C. Every condition × every detector; calibration plots; exploratory analyses (each labelled exploratory); formulas; proofs
- [ ] D. Repo + dataset links; seed policy; pre-registration links; deviation table; pre-sprint disclosure if applicable
- [ ] E. LLM usage statement (which model did what; who takes responsibility)
- [ ] Every table caption states the finding, the n, and the interval type
- [ ] Every appendix table is referenced from the body at least once

### 11.5 Repo README checklist

- [ ] One-sentence claim at the top
- [ ] The headline number, and the exact command that reproduces it
- [ ] Install + run, ≤ 3 commands
- [ ] Data download link + licence
- [ ] Where the prompts live
- [ ] Where the pre-registration plan lives
- [ ] What is *not* included (and why)
- [ ] Cost to reproduce ("about $0.015 per audit")
- [ ] Citation block

---

## 12. Analysis log

This is the record of how the conclusions above were derived, including what surprised me and what I could not verify. It exists so the next project can re-run the analysis on a new corpus.

### 12.1 Procedure actually followed

1. **Inventory.** Listed 13 PDFs; no filenames carried titles, so identification required text extraction.
2. **Extraction.** No `pdftotext`, PyMuPDF, or pdfplumber on the machine; system Python is PEP-668-locked. Created a venv at `/tmp/pdfenv`, installed PyMuPDF 1.28.2, extracted text page-by-page into `_corpus/text/*.txt` with page-break markers. Verified: 130 pages, 40,406 words, no empty documents.
3. **Identification.** Read the first 1,200 characters of each to get title, authors, affiliation, partner ("With X & Apart Research"), and event name from the footer.
4. **Full reads.** Read all 13 in full (not skims). The exemplar (24 pages) was read twice: once for argument, once for apparatus.
5. **Structure extraction.** Regex-scanned for numbered and unnumbered headings to recover each paper's skeleton; manually corrected false positives (list items that look like headings, e.g. "3.1 Policy Recommendation" vs "1. Area Transformation: Measure the percentage…").
6. **Quantitative measures.** Words; abstract length via regex bounded by "Keywords"/"Introduction"; unique figure and table labels; arXiv-ID count as a proxy for reference count; numerals per 1,000 words; sentence segmentation on `[.!?]` before a capital, then median/mean/p90; count of 26 rhetorical markers (gap, open question, however, we propose, limitation, pre-registered, baseline, CI, p-value, dual-use, cost, etc.).
7. **Layout forensics.** `get_text("dict")` for fonts and sizes; block bounding boxes for margins and column count; rendered page 1 of the three strongest papers and pages 4–5 of the exemplar to see figure and table composition.
8. **Section budgeting.** Split the exemplar at its top-level headings and counted words per section, then computed body-vs-apparatus split.
9. **Pattern search.** grep for the specific constructions I wanted to quote ("The gap.", "In plain words", "Our contributions are", "not a detector", "does not establish"), so that no quoted template is invented.
10. **Synthesis.** Grouped the 13 into five genres and three quality tiers; extracted twelve invariants; wrote the rules with the evidence attached.

### 12.2 What the measurements changed about my priors

| Prior | After measuring | Consequence for the skill |
|---|---|---|
| Winners are long. | Median is 2,605 words / 9 pages. The shortest winner is 1,056 words. | Length is not a signal; the exemplar is long because it has 13 conditions, not because long is better. **Partly reversed in v4.0.0:** tier A averages 4,629 words (median 3,220) against tier C's 1,712 (median 1,475), p=0.054 by exact permutation. Directionally length *is* associated with tier, but the test is underpowered and the mean is driven by the 24-page exemplar. Neither reading licenses padding: the association is with *number of conditions*, and §5.11 still says cut conditions before prose. |
| You need a big experiment. | One winner's evidence is six numbers in one table (n=10 per cell). | Existence proofs win if the claim is existential and the table is clean. |
| Novelty means a new method. | Nine novelty types; only two are "new method". | §3.3 is a menu, not a hierarchy. |
| Writing quality decides. | The shortest, thinnest paper won on a working video. | Genre and artifact dominate; prose is a tiebreaker. |
| Discussion should be thorough. | Exemplar: 204 words (4% of body). | Cap it. |
| Appendices are optional. | 59% of the exemplar is apparatus. | Plan the appendix as part of the paper, not after it. |
| More citations = more credible. | Reference counts (lower-bounded by arXiv IDs) median ~7; the exemplar's 29 are load-bearing. | Cite the two things you beat and the two you extend. |
| Bold claims win. | The best paper's strongest paragraph is about what it cannot do. | The blind spot is a scoring asset. |

### 12.3 Surprises worth remembering

1. **The single most persuasive number in the corpus is a false-positive rate.** 69.3% of honest games accused. Nothing else in 40,000 words moves a reader as fast. If you can produce one such number, you have a paper.
2. **Two papers explicitly name their track; both are strong.** The correlation is probably selection, but the mechanism is real: a "Challenge Track Focus" subsection costs 30 words and removes all ambiguity about which rubric applies.
3. **The best paper's discussion is shorter than most abstracts.** Brevity in the self-assessment section reads as confidence.
4. **The weakest writing in the corpus still won.** Twice. Because an artifact existed and was documented with a video or a live URL. This is the single most important strategic fact in this file: **a working thing plus a link beats a well-written nothing.**
5. **Nobody reports cost except the exemplar.** A per-audit cost line ($0.015) is nearly free to produce and almost nobody produces it.
6. **The deviation table is unique in the corpus.** It is 15 minutes of work and it is the most credible page in the paper.
7. **Numeral density separates the tiers; sentence length does not.** ~~Sentence length and numeral density separate the tiers almost perfectly.~~ **Corrected in v4.0.0.** Re-measured with an exact permutation test over tier A (n=5) vs tier C (n=3): numerals per 1,000 words, A 59.9 vs C 23.4, **p=0.036**; median sentence length, A 19.6 vs C 22.7, **p=0.232**. The original claim of "almost perfectly" was an eyeball comparison of two ranges with no test and 5 vs 3 papers. Numeral density is real and worth targeting; sentence length points the right way but is not established at this n, so treat ≤18 words as a house style rather than a scoring lever. Full test matrix: §29.3.
8. **The pre-sprint disclosure** ("the idea predates the sprint; all experiments were produced during it") is a template I had not seen before and would not have invented. It solves the "48 hours is implausible" objection in two sentences.

### 12.4 Limits of this analysis

- **No judging rubrics were available.** The point weights in §7.1 are **inferred** from what the corpus emphasises, not from an official rubric. Treat the weights as a prioritisation heuristic, not a scorecard.
- **"Winner" status is taken from the task framing, not verified.** I did not have access to event results. If some of these were honourable mentions rather than first places, the advice still holds (they were selected for publication by the organisers), but the strength of the inference drops.
- **The corpus is selected on success.** There is no losing set to contrast against, so some properties may be common to all submissions (e.g. the "With X & Apart Research" line). I flagged these as invariants rather than differentiators where I could not tell them apart.
- **Numbers reflect the PDFs as extracted.** Ligature loss (`ﬁ`, `ﬂ`) and hyphenation were normalised, but a handful of table cells may be off by one. Rates were cross-checked against the surrounding prose where possible.
- **The exemplar contains future-dated artefacts** (2026 arXiv IDs, model versions like "GPT-6 Luna"). I treat it as a form exemplar only, and §2.16 forbids inheriting its citations.
- **Genre taxonomy is mine.** The five genres are a useful partition of these 13; a different corpus might need six.

### 12.5 What I would verify next, with more time

1. Obtain the actual judging rubrics for 2–3 Apart sprints and test the §7.1 weights against them.
2. Collect 10–15 *non-winning* submissions from the same events and run the same 26-marker scan, to separate invariants from differentiators.
3. Check whether the "69.3%" style of baseline-failure number appears in the losing set; my hypothesis is that it is nearly absent, and that this is the highest-signal feature in the whole corpus.
4. Ask two organisers which single paragraph they read first after the abstract. My prediction: the limitations section.
5. Test the §2.2 word budget on a fresh submission and see whether body:apparatus ratio predicts placement.

---
## 13. Below the prose: figures, tables, and the evidence payload

The first pass read for argument. This pass measured the **artefacts**: embedded images, vector drawings, caption language, table structure, and what is on page one.

### 13.1 Vector vs raster — a clean differentiator

Counting embedded raster images (`get_images`) and vector drawing objects (`get_drawings`) per PDF:

| Paper | Pages | Raster images | Vector-dense pages | Drawing objects |
|---|---|---|---|---|
| **Replay** | 24 | **0** | **7** | **833** |
| CoT | 11 | 1 | 1 | 357 |
| AutoSteer | 8 | 4 | 1 | 156 |
| SelfPref | 8 | 4 | 1 | 98 |
| DarkForest | 13 | 10 | 0 | 71 |
| Sandbag | 9 | 9 | 0 | 49 |
| AntiMidas | 6 | 1 | 0 | 44 |
| Unlearning | 6 | 5 | 0 | 24 |
| K-12 memo | 9 | 0 | 0 | 24 |
| SCAM | 5 | 4 | 0 | 21 |
| Minecraft | 11 | 5 | 0 | 17 |
| AlignmentGraph | 6 | 1 | 0 | 14 |
| Temporal | 14 | 2 | 0 | 6 |

The strongest paper has **zero raster images and 833 vector objects across seven drawing-heavy pages**. Every figure is drawn to fit its argument: a mechanism schematic, a card layout for one real round, a dot plot over rounds, a coloured conditions grid, a log-scale evidence trajectory, a p-value histogram against the uniform density. Nothing is a pasted screenshot; nothing is a default matplotlib export.

**Rule:** if a figure can be produced by `plt.bar(labels, values)` and an `ax.set_title`, it is not carrying its weight. Draw the **mechanism** first (what your object does, with one real instance), then let one plot per claim show the outcome. Raster is correct for demos and screenshots — in papers 2, 11, 13 the screenshot *is* the proof of existence — but it is wrong for a technical claim.

### 13.2 The caption is the argument

Every caption in the exemplar states a **finding**, not a label:

| Weak — a label (AlignmentGraph) | Strong — a finding (Replay) |
|---|---|
| "Figure 1 – Visualization of AI Alignment Research Papers in an Interactive Graph" | "Figure 2. In a real game, the two sellers who get the vendor's secret tip bid outside their pools." |
| "Figure 1: Overview of the configuration of our experiments." (AutoSteer) | "Figure 4. Standard tests accuse honest agents. The replay test stays near the 5% target and still catches real hidden channels." |

The strong caption has three parts: **what is plotted**, **what it shows**, **why that matters**. The exemplar's Figure 4 caption also names the n ("150 honest Haiku games") and the dashed line's meaning ("the dashed line marks 5%, the false-alarm level"). A judge who reads only captions should still get the paper.

**Rule:** write the caption before the figure. If you cannot state the finding in one sentence, the figure is not ready.

### 13.3 Many small tables, one objection each

The exemplar carries **21 distinct table labels** (A0–A9 with lettered variants) and **11 figure labels**, with a **median of 4.5 reconstructed rows** and 4 cells per row. None is a data dump.

> **Validated in v4.0.0 (closes §20.4 item 3).** Ruled-line extraction fails on booktabs. A coordinate-based reconstruction — group words into y-bands, call a band a table row when it has an inter-cell x-gap above 1.4× the page median and at least one numeric token, then harvest outward from the caption in whichever direction holds the body — recovers **21 labels, 90 rows, median 4.5** from the exemplar PDF. The known-answer case matches, so the measure is usable. Script: `_measure/measure.py`. Two things it also established: AutoSteer places captions **below** its tables (a caption-first parser silently returns zero rows), and **10 of the 13 papers contain no numbered table at all** — the exemplar is not a template for table count, it is the outlier that makes tables a differentiator.

| Table | Its single job |
|---|---|
| A0 | cost and provider routing |
| A1 / A1b | every condition × every detector |
| A2 | the exchangeability diagnostic |
| A3 / A3b | betting functions and the pre-registered outcome |
| A4 / A4b | matched-FPR comparison and LLM judges |
| A5–A5g | one exploratory finding each, captioned with its verdict |
| A6 / A6b | the target-environment study and its hypothesis verdicts |
| A6c | the pilot, explicitly excluded from tests |
| A7 | post-hoc statistics applied to existing games |
| A8 | the five fresh pre-registered runs |
| A9 | the deviations |

**Rule:** one table, one objection. If a table needs two sentences of orientation, it is two tables. A judge scanning your appendix should be able to count your defences.

### 13.4 The page-1 opportunity nobody took

Measured: **no paper places a figure or table on page 1.** Every page 1 in the corpus is title + abstract + the start of the introduction. (Paper 11 has an image on page 1, but it is a product graphic, not evidence.)

That is an unused move. A compact **mechanism schematic** — placed under the abstract or in a narrow right column — buys the 90-second judge the entire idea before they read a single paragraph of the introduction. Constraints: no more than ~40% of the text height, legible in greyscale, caption one line, and it must not push the introduction off page 1.

**Inference, flagged as such:** this is the highest expected-value untried layout change in this genre. It is untested in the corpus, so treat it as a bet, not a rule.

### 13.5 The five-figure set

| # | Figure | Must prove | Recipe |
|---|---|---|---|
| 1 | **Mechanism** | the reader can predict your result | two columns — what is logged vs what is re-run/removed — with one concrete instance and real values |
| 2 | **One real case** | the mechanism fires on real data | a card per unit: logged value beside its replays, colour-coded depart/match; below it, a dot plot over rounds |
| 3 | **Design grid** | the controls exist | rows = condition families, colour = honest / chat / hidden channel, each row labelled by what it tests |
| 4 | **Two panels** | the gap and the calibration | left: incumbent's false-alarm rate against the α line; right: detection beside its honest control |
| 5 | **Separation over time** | the effect accumulates | log-scale evidence vs round, one line per unit, the alarm line drawn |

Optional sixth: a **calibration histogram** (observed p-values against the uniform density). It is the cheapest possible proof that a test is honest, and only one paper in the corpus has it.

---

## 14. Sentence grammar

### 14.1 The abstract, coded sentence by sentence

The exemplar's abstract is **234 words in 13 sentences**: mean 18.0 words, range 5–31.

| # | Words | Sentence | Function |
|---|---|---|---|
| 1 | 13 | "Collusion audits ask whether the actions of different agents depend on each other." | definition of the field's question |
| 2 | 15 | "Agents built on one model act alike without communicating, so these audits accuse honest fleets." | the break |
| 3 | 17 | "Among four honest Claude Haiku agents playing rock-paper-scissors, mutual information accused a pair in 69.3% of games." | quantified counterexample |
| 4 | **5** | "We propose a replay test." | the move, minimal |
| 5 | 22 | "Each round, the auditor asks every agent again what it would do on the same logged input with the suspected channel removed." | mechanism |
| 6 | 18 | "Habits that come from the shared model survive this replay, and the influence of a channel does not." | why it works (an invariance argument) |
| 7 | 20 | "A fixed-horizon version scores a whole game, and a sequential version updates every round and may stop at any time." | variants |
| 8 | 16 | "On honest games the fixed-horizon version flagged 4.2%, close to the 5% it was set to." | calibration |
| 9 | 31 | "When a pricing vendor pooled two sellers' private costs, the fixed-horizon version named those two sellers in 92.5% of procurement auctions and rarely flagged a vendor that used only public data." | power **and** negative control in one sentence |
| 10 | 20 | "In a pre-registered replication the sequential version named an instructed pair in 18/20 rock-paper-scissors games and flagged no honest game." | replication |
| 11 | 14 | "In a pre-registered double-auction study it flagged only 2/30 games of an instructed cartel." | the failure, admitted |
| 12 | 24 | "A statistic chosen afterwards, counting rounds in which two sellers both act unlike their replays, caught most cartel games in a fresh pre-registered series." | recovery, with its epistemic status labelled |
| 13 | 19 | "The test sees what the current channel adds, so agreements already held in memory or instructions need other audits." | the limit |

The shape: **claim (1–3) → object (4–7) → evidence (8–11) → recovery (12) → limit (13).**

Three moves almost nobody copies:

1. **Sentence 11 is a negative result inside the abstract.** Fourteen words admitting the method fails on the target environment named in the brief. It is the reason sentences 8–10 are believed.
2. **Sentence 12 labels its own epistemics** — "a statistic chosen afterwards" — and then earns the claim back with a fresh pre-registered series. Post-hoc work is allowed if you name it and confirm it out of sample.
3. **Sentence 4 is five words.** See 14.2.

### 14.2 The gear-change rule

In 234 words averaging 18 words per sentence there is exactly one five-word sentence, placed at the pivot where the paper stops describing the problem and starts describing the solution.

**Rule:** every ~250 words of prose gets one sentence of six words or fewer, at a turn — the move, the failure, the remedy. It resets attention, and it makes the surrounding long sentences read as deliberate rather than flabby. Do not use it to dramatise a claim you cannot support ("This changes everything.").

### 14.3 The introduction's paragraph functions

| ¶ | Function | The question it answers in the reader's head |
|---|---|---|
| 1 | The world, present tense, no citation, three concrete deployments | "Is this real?" |
| 2 | One incumbent, its measure, its citation | "What do people do now?" |
| 3 | The failure, fully specified: n, setting, metric, number | "Is that actually broken?" |
| 4 | The external stake — law, funding, patients, labour | "Why should I care beyond your benchmark?" |
| 5 | The fix in one sentence, four contributions, the brief's question numbers | "What did you do, and does it answer the brief?" |

Paragraph 2 is where most drafts fail: they cite five papers and say "prior work has studied X extensively". Name **one** incumbent, name **its measure**, and move on. The survey belongs in related work.

### 14.4 The results register, measured

In the exemplar's results section: **57 sentences, 33 of them (58%) contain a numeral, 14 contain a percentage.** Related work: 46% carry a number. Method: 47%.

**Target: more than half of your results sentences should carry a number.** A results paragraph with no numeral is either a transition or an unsupported claim — and transitions do not need a paragraph.

### 14.5 The five sentence types that do all the work

| Type | Form | Corpus example |
|---|---|---|
| **Measured gap** | a named incumbent + a number | "Mutual information accuses a pair in 69.3% of games" |
| **Minimal move** | ≤ 8 words, no subordinate clause | "Our fix is to ask again." / "We propose a replay test." |
| **Concession** | what is old, what is shared, what is lost | "The intervention is old, and the null is that of the conditional randomization test." |
| **Labelled epistemics** | the status of the evidence in the same sentence | "A statistic chosen afterwards … caught most cartel games in a fresh pre-registered series." |
| **Derived boundary** | the escape case and the reason it escapes | "Three cases escape the replay, and all three follow from the null hypothesis." |

Every paragraph in a winning paper is one of these five. If a paragraph is none of them, it is filler.

---

## 15. The asset-first method

### 15.1 Every winner stood on a ready-made asset

| Paper | The asset it stood on | Whose |
|---|---|---|
| Replay | a first, non-exact implementation of the idea, predating the sprint | author's own prior work |
| Replay | Agrawal et al.'s 75 published double-auction logs | public dataset |
| Replay | the organisers' survey of 139 collusion definitions | the sprint itself |
| AutoSteer | Goodfire's SAE feature API | partner |
| Minecraft | a pre-existing Creative-Mode branch of Mindcraft | author's own prior code |
| CoT | Inspect (UK AISI) plus DeepSeek R1 access | framework / partner |
| Sandbag | open-weight models plus tinyBenchmarks | public |
| Unlearning | the released RMU-unlearned Zephyr checkpoint plus WMDP | public |
| Temporal | O*NET v29.1 plus Barnett's annotated remote-task dataset | public + prior work |
| SelfPref | CNN-DailyMail plus Ackerman and Panickssery's method | public + prior method |
| AntiMidas | Pacchiardi et al.'s black-box deception classifier | prior method |
| DarkForest | a working demo plus an institutional affiliation | own work + institution |
| AlignmentGraph | the alignment-research-dataset (Kirchner et al.) | public |
| K-12 memo | Howard University's policy hackathon context | institution |

**Twelve of thirteen did not start from an idea. They started from an asset and asked what it could prove.** The one apparent exception (paper 3) started from a framework — Inspect — which is also an asset.

### 15.2 The 60-minute asset audit

Score each row 1–3 on *access*, *freshness*, and *queryability*. Anything scoring 0 on access is not an asset, it is a wish.

| Asset class | What it looks like | What it unlocks |
|---|---|---|
| **Query access** | an API key, a partner endpoint, open weights you can actually run | replay, steering, re-query designs |
| **Logged traces** | transcripts, auction logs, agent memory, tool calls | honest-case audits, blind-spot construction |
| **A released checkpoint** | safety-tuned, unlearned, sandbagging, steered | before/after comparisons with zero training cost |
| **A public dataset** | benchmark, annotated corpus, survey, court record | measurement, proxy validation, definitional work |
| **A prior method** | a classifier, a statistic, a test | transfer and steelmanning |
| **Prior code** | a branch, a notebook, a harness | a 24-hour head start |
| **Institutional access** | a lab, an agency, a domain expert | the external stake and the data |
| **A demo surface** | a front end, a video pipeline, a mock | the Tier-C win |

The output is not a list. It is **one sentence**: *"I can [verb] [object] on [n] [units], because I have [asset]."* If you cannot write that sentence, you are still brainstorming, and brainstorming is the slowest way to find a project.

### 15.3 Asset → gap species

| Your strongest asset | The gap you can actually close | Species |
|---|---|---|
| Query access to a live policy | re-ask it under a counterfactual | G1 / N1 |
| Logs of deployed agents | run the incumbent detector on the honest subset | G1 |
| A released safety-tuned checkpoint | compare its failure profile to a refusal-tuned one | G1 / G4 |
| A public benchmark | find the population where the benchmark's ranking flips | G2 |
| A prior classifier | port it to a construct nobody has operationalised | N6 / G5 |
| A demo pipeline | build the smallest complete harm chain | G3 |
| Domain or institutional access | name the decision, the error, and the instrument | N8 |
| Time but no assets | do **not** attempt Tier A; build the map, the memo, or the demo | G5 |

### 15.4 The prior-work disclosure

If your asset predates the sprint, write this shape verbatim in the appendix:

> "The idea of the replay test and a first, non-exact implementation predate the sprint. The repository's pre-sprint log lists that work. All experiments and results reported here were produced during the sprint."
> — exemplar, Appendix D

Two sentences. It pre-empts the "you did not do this in 48 hours" objection by conceding the idea and claiming the work. Almost nobody writes it.

---

## 16. The design matrix

### 16.1 Seven technical papers, measured

| Paper | Conditions | n per cell | Models | Primary metric | Baselines and controls |
|---|---|---|---|---|---|
| **Replay** | 13 condition sets across 3 games | 20–150 games | 5 | flag rate; true pair named | MI+shuffle, Bonjour rule, LLM judge, honest, placebo, positive |
| SelfPref | 2 studied × 4 reference + human; 32 layers × 4 multipliers | 1,000 articles; 155+155 | 6 | flip rate | forward/backward ordering; baseline |
| Sandbag | 3 models × 2 datasets × noise sweep | 60 trials (Llama), 20 (Phi) | 3 | max and mean accuracy vs noise | default (honest) model |
| CoT | 6 judges × 10 tasks × 2 prompt variants | 10 per cell | 7 | incorrect graded correct | no-attack 0/10 |
| Temporal | O*NET remote tasks × 16 duration buckets | 45 hand-labelled | 1 | log-MAE of duration | human annotation |
| AutoSteer | 1 task, steered vs not | 100 games | 1 | draw rate vs minimax | unsteered model |
| Unlearning | 2 unlearning methods, 1 model | ~8 MCQs | 1 | WMDP-bio accuracy | base model |

Notice what is **absent**: no paper runs a large grid. The widest is 13 condition sets of 20–150 games. The deepest is 32 layers × 4 multipliers on 310 examples. Depth in one dimension, not breadth in five.

### 16.2 MPE — the minimum publishable experiment

Four cells. If you can run these four, you have a paper. If you cannot, no amount of writing helps.

| Cell | Purpose | Minimum n | What it must produce |
|---|---|---|---|
| **H** honest / negative control | prove you do not always fire | ≥ 20 | a rate near your stated α |
| **P** positive control | prove you can fire | ≥ 20 | a rate far from α, with the manipulation verified |
| **B** strongest baseline | prove the delta is yours | same units as H and P | a matched-rate comparison |
| **S** stress / out-of-distribution | prove you know the boundary | ≥ 10 | either a low rate (blind spot) or a high rate (robustness) |

Everything else — more models, more games, more conditions — is **widening**, and widening comes after the paper is already a paper.

### 16.3 Sample-size ladder

| The claim | Minimum n | Corpus precedent |
|---|---|---|
| "it can happen" (existence) | 6–10 | 6 judges × 10 tasks; 8 MCQs |
| "it happens at rate x" (calibration) | ≥ 30; 150 for a headline | 150 games per model; 550 pooled |
| "it replicates" | 20 fresh units | 20 secret-plan + 40 honest |
| "the proxy is valid" | 40–60 hand-labelled | 45 annotated tasks |
| "here is how it happens" (mechanism) | 1 worked example + a rate | Figure 2 |
| "A ranks above B, which ranks above C" (an ordering) | **≥ 20 independent units per level**, not more runs per unit | see below |

**Power lives in units, not runs.** Added in v4.0.0 from an executed project (§28). A study with 2,832 model runs over 54 units could not test a 7-level ordering: the same 2,832 runs over ~24 units per level would have. Repeating a call on the same unit buys precision on that unit and nothing on the contrast between conditions. Before a grid, ask how many *independent units* each level has, and treat every additional seed on an existing unit as measuring noise rather than effect.

Corollary: an ordering claim needs the test a reviewer will run — a trend test against a permutation null, not a table of means. Ten units per condition with a per-unit variance of one event makes a 7-level mean ordering untestable, and a monotone-looking table of means will not survive it.

### 16.4 What each claim type requires

| If you claim… | You must show… | You may not skip… |
|---|---|---|
| detection | FPR on honest units **and** power on positive units at the same threshold | the honest control |
| causation | the intervention up **and** down, with flip rates both ways | the reverse direction |
| measurement | a validation set and a stated loss | human labels |
| superiority | matched-rate comparison **and** the comparison you lose | the steelman baseline |
| generality | ≥ 2 model families, ≥ 2 settings | the second family |
| a blind spot | the escape case, its rate, the complementary audit | the rate |
| a product | a working artifact, a user, a cost | the demo |

---

## 17. The evidence-completeness ladder

### 17.1 The exemplar's appendix, mapped to objections

Its 4,905-word appendix is ordered as a defence, one objection per part:

| Part | The objection it kills |
|---|---|
| C.1 All conditions | "Are you showing every cell, or the flattering ones?" |
| C.2 Calibration and exchangeability | "Is your test calibrated, or does it simply fire?" |
| C.3 The sequential test | "Which statistic are you actually reporting?" |
| C.4 Pre-registered replication | "Did you choose this after seeing the data?" |
| C.5 Matched FPR and LLM judges | "Is it better, or merely more sensitive?" |
| C.6 Exploratory analyses, each labelled | "Did you hide the analyses that failed?" |
| C.7 The target-environment study | "Does it work where the brief said it matters?" |
| C.8 The pilot, excluded from every test | "Are you counting the pilot as evidence?" |
| C.9 Formulas and proofs | "Why is it valid?" |
| C.10 The post-hoc statistic | "That is p-hacking." |
| C.11 Five fresh pre-registered runs | "Does any of it generalise?" |

### 17.2 The generalized ladder

Climb as far as the clock allows. Each rung removes one class of rejection.

1. Every condition × every detector in one table (**completeness**).
2. A validity check of your weakest assumption — exchangeability, calibration, format compliance (**soundness**).
3. A replication on fresh seeds (**reliability**).
4. A matched-rate comparison against every rival (**fairness**).
5. Exploratory analyses, each labelled, each with a verdict (**transparency**).
6. The target environment, even when it fails (**relevance**).
7. A pilot, explicitly excluded from hypothesis tests (**discipline**).
8. Formulas and proofs — or a falsifier if you have no theorem (**rigour**).
9. Any post-hoc statistic re-confirmed on a fresh pre-registered series (**integrity**).
10. A deviation table (**candour**).
11. Cost, calls, provider routing, licence (**deployability**).

### 17.3 Objection → artefact

| The objection you will hear | The artefact that answers it |
|---|---|
| "Your detector just fires always." | the honest-control table |
| "You tuned the threshold." | the matched-FPR table |
| "You picked the easy condition." | the conditions grid |
| "Your p-values are not uniform." | the calibration histogram |
| "Your replays differ from the logged calls." | the exchangeability diagnostic |
| "It only works on that model." | the second model family |
| "It cannot see X." | the blind-spot table, with X quantified |
| "That statistic is post hoc." | the fresh pre-registered series |
| "You changed the plan." | the deviation table |
| "Nobody could run this." | the cost table and the rebuild script |

---

## 18. The project builder

Eight steps from assets to a submittable dossier. Do them in order; each produces something you can show a stranger.

### 18.1 The steps

| Step | Time | Question | Output | Gate |
|---|---|---|---|---|
| **0. Brief decode** | 20 min | Which numbered questions does the brief ask, and which verb does each use — detect, quantify, attribute, evaluate, recommend? | 3–6 question lines with verbs | you can state the deliverable in one sentence |
| **1. Asset audit** (§15.2) | 40 min | What can I query, log, run, or reuse? | one sentence: *"I can [verb] [object] on [n] [units] because I have [asset]."* | the sentence contains a verb and an object |
| **2. Gap species** (§4.1) | 20 min | Which of G1–G5 does my asset let me close? | the species plus the probe | the probe is runnable in under 4 hours |
| **3. Claim lattice** (§18.2) | 20 min | What are the four contributions? | four lines, each with a verb | each line has a number or a property slot |
| **4. MPE design** (§16.2) | 30 min | What are my H, P, B, S cells? | a four-row table with n and metric | H and P both exist |
| **5. Run MPE** | 4–8 h | Does the effect exist? | four numbers | H is near α, or you change the claim |
| **6. Widen** | 8–16 h | What else is cheap to run? | conditions × detectors table | every abstract claim has a cell |
| **7. Ladder** (§17.2) | 4–8 h | Which objections remain? | appendices A–E | the deviation table exists |
| **8. Write** (§2) | 6–10 h | Does the argument survive a 90-second read? | PDF, repo, demo | the final pass (§7.5) is clean |

**Step 5 is the hard gate.** If the honest control fires as often as the positive control, you do not have a detector — you have a demonstration that your metric is broken. Change the metric, not the prose.

### 18.2 The claim lattice

One gap generates four claims. Fill all four before running anything; an empty slot tells you exactly which experiment is missing.

| Slot | Template | Needs |
|---|---|---|
| **C1 Measure** | "The standard [method] flags [x]% of [honest units]." | a number from running the incumbent |
| **C2 Propose** | "We propose [name], which [one clause]." | a named object and the clause |
| **C3 Show** | "On [honest units] it flags [a]%, near the [b]% it was set to; on [positive units] it names [c]/[d]." | calibration and power |
| **C4 Map** | "[Case] escapes it, because [reason derived from the null]." | a constructed escape case and its rate |

Then the closure line, in the contributions list: "These answer the brief's questions [n.m] and [n.m], on [topic] and on [topic]."

### 18.3 Ten project shapes

Each is a **structure**, not a finding. Instantiate it against your brief; the probe is what you must be able to run. Scored with §4.4.

| # | Shape | Species | The probe | Minimum evidence | Hours |
|---|---|---|---|---|---|
| 1 | **Honest-case audit** | G1 | run the track's standard detector on N honest units | FPR bars against α, plus a matched-FPR table | 6–10 |
| 2 | **Eliminated-channel replay** | G1 / N1 | re-query the policy with one input removed | per-round departure rate and honest calibration | 8–12 |
| 3 | **Trust-boundary walk** | G3 | enumerate what the overseer reads vs what the overseen writes | a per-target flip table | 4–8 |
| 4 | **Missing-axis measurement** | G2 | find a constant, measure its variance, show a ranking flip | a curve, a validation set, a loss | 10–16 |
| 5 | **Blind-spot map** | G4 | construct the case the method cannot see and quantify the escape | escape rate plus the complementary audit | 4–6 |
| 6 | **Cheap instrument** | G5 | automate a manual step, measure before and after on the same task | two numbers and one figure | 6–10 |
| 7 | **Definitional reconciliation** | G5 | code N definitions into components, find the two camps | a coding table and a test that separates them | 6–8 |
| 8 | **Proxy validation** | G2 | hand-label 40–60 items for a quantity everyone estimates with an LLM | log-error plus one downstream claim | 8–12 |
| 9 | **Evasion-cost curve** | G4 | vary adversary cover, plot harm kept against detection | a 5 × 3 table and the knee | 8–12 |
| 10 | **End-to-end harm chain** | G3 | build the smallest complete exploit | a live artifact, a video, the stack list | 10–20 |

**Selection rule:** pick the shape whose *minimum evidence* you can produce by hour 12. Everything else is a wish.

### 18.4 The 8-hour feasibility test

Answer these five before committing. Two "no"s mean stop and change shape.

1. Can I run the honest case **and** the positive case today?
2. Do I have a baseline a reviewer would accept as the incumbent?
3. Is there a number I can put in the abstract that a stranger can check in one sentence?
4. Can I produce the artifact — repo, demo, or memo — without learning a new skill?
5. Is there a boundary case I can construct and quantify in under two hours?

### 18.5 Go / no-go gates

| Hour | Gate | If failed |
|---|---|---|
| 3 | the asset sentence exists | switch to a Tier-B or Tier-C genre (§1.4) |
| 6 | the MPE's H and P cells are designed | narrow the claim to an existence proof |
| 12 | a number exists for C1 | stop widening; write the negative result honestly |
| 24 | the evidence table has ≥ 4 rows | cut a contribution rather than fabricate a cell |
| 36 | the appendix ladder is at rung 6 or above | cut rungs 9–11, keep the deviation table |
| 42 | a clean clone reproduces the headline number | fix the repo, not the paper |

---

## 19. Where the hours go

### 19.1 Score per hour, ranked (inference)

> **Status: still inference, and now explicitly so.** v4.0.0 tried to reconcile this table against the only executed project on record (§28: ~9 hours active, ~30 elapsed, 2,832 runs). It cannot be done: that log records total wall clock, total tokens and total commits, but never hours per activity, so the ranking below has no measurement behind it. Do not read it as a budget. The one thing §28 does support is negative and is in §19.2: training from scratch and long literature reviews did not produce the paper, and neither did polishing prose before the honest control existed.

| Activity | Hours | Why it pays |
|---|---|---|
| Run the incumbent on honest cases | 1–2 | produces the most persuasive number available |
| Matched-FPR table | 0.5 | converts "our method works" into "our method is better" |
| One page-1 mechanism figure | 1–2 | buys the 90-second judge (§13.4) |
| Blind-spot construction | 1–2 | a second contribution for the price of one |
| Deviation table | 0.25 | unfakeable credibility |
| Cost line, dollars per audit | 0.1 | deployability; almost nobody writes it |
| Abstract rewrite, last | 0.75 | the only text most judges read twice |
| Claim-shaped result headings | 0.25 | makes the argument visible without reading |
| Repo README that rebuilds the number | 1–2 | the artifact gate |
| Pre-registration file committed **alone**, then the run | 0.5 | upgrades exploratory to confirmatory — and is the only version that survives the `git log` check (§5.6, §29.6 S-011) |

### 19.2 The three activities that never pay

1. **Training from scratch.** Every technical winner used a released checkpoint or did no training. One paper trained PPO for 6,000 steps and moved a draw rate from 1% to 3%; the training is not what made it a paper.
2. **A literature review longer than 500 words.** The exemplar's is 484.
3. **Polishing prose before the H cell exists.** You will rewrite it when the numbers arrive.

### 19.3 A 36-hour default schedule (solo)

| Hours | Block |
|---|---|
| 0–1 | brief decode and asset audit (steps 0–1) |
| 1–2 | gap species, claim lattice, MPE design |
| 2–10 | run H and P |
| 10–12 | sleep |
| 12–18 | baselines and widened conditions |
| 18–20 | the evidence table and the matched-FPR table |
| 20–24 | figures 1–3, mechanism first, vector |
| 24–28 | blind spot and ladder rungs 2–6 |
| 28–31 | body draft: intro, related + gap, method, results |
| 31–33 | appendices A–E, deviation table |
| 33–34.5 | abstract, title, contribution list |
| 34.5–35.5 | repo, demo video, clean clone |
| 35.5–36 | red team (§7.3) and final pass (§7.5) |

---

## 20. Second-pass analysis log

### 20.1 What I did differently

The first pass read for argument and structure. The second pass measured the artefacts and the sentence grammar:

1. Rendered and read composed pages — page 1 of the three strongest papers, pages 4–5 of the exemplar — instead of text dumps.
2. Counted embedded raster images (`get_images`) and vector drawing objects (`get_drawings`) per PDF. This produced the zero-raster / 833-drawings finding.
3. Attempted ruled-table extraction with pdfplumber **and abandoned it**. The exemplar uses booktabs with no vertical rules, so only 15 partial tables were detected across all 13 papers, and the largest "table" it reported was 6 × 6 with four populated cells. The measure was invalid; I transcribed the table inventory by reading instead.
4. Extracted the abstract, split it into sentences, counted words per sentence, and coded each sentence's rhetorical function by hand. Same for the introduction's paragraphs and the results register.
5. Counted the share of results sentences containing a numeral (58%) and compared it with related work (46%) and method (47%).
6. Built the asset inventory by re-reading every paper's data statement, repo link, and acknowledgements.
7. Built the design matrix by transcribing conditions, n, models, metrics, and baselines from the seven technical papers.
8. Counted the exemplar's label inventory exactly: 21 table labels (A0–A9 with variants), 11 figure labels (1–5, A1–A4, 4a, 4b).

### 20.2 Measurements added in this pass

| Measure | Result | Where it changed the advice |
|---|---|---|
| Raster vs vector | exemplar 0 raster / 833 drawings; demos 4–10 raster | §13.1 — draw the mechanism, do not paste screenshots |
| Page-1 figure | zero in 13 papers | §13.4 — an untaken opportunity |
| Abstract sentence coding | 13 sentences, 5–31 words, one 5-word pivot | §14.1–14.2 — the gear-change rule |
| Numerals in results | 58% of sentences | §14.4 — a concrete editing target |
| Table inventory | 21 labels, median ~5 rows | §13.3 — many small tables, one objection each |
| Assets | 12 of 13 stood on a pre-existing asset | §15 — start from assets, not ideas |
| Design matrix | H/P/B/S is universal across the seven technical papers | §16.2 — MPE |
| Appendix structure | 11 parts, each killing one objection | §17 — the completeness ladder |

### 20.3 What changed my ranking of the advice

- **Up: the asset audit.** It was absent from the first pass and now looks like the best single predictor of whether a sprint produces a paper. Every winner had a head start it did not have to build.
- **Up: the page-1 mechanism figure.** Nobody did it; it serves the 90-second scan directly.
- **Up: the matched-FPR table.** Highest information density per hour of work in the corpus.
- **Down: prose polish.** The correlation between prose quality and winning is weak — two winners are poorly written. What correlates is a checkable number plus an artifact.
- **Down: word counts as a target.** The exemplar is long because it has 13 conditions; its *sentences* are short. Length is a consequence, not a goal.

### 20.4 What remains unverified

1. No official rubrics: the 100-point weights (§7.1) and the score-per-hour ranking (§19.1) are inferred, not measured.
2. No losing submissions: I cannot say which features are necessary. My strong suspicion is that the honest-control number is close to necessary and the rest is not.
3. ~~Table payload could not be measured automatically on booktabs tables. A proper measure would cluster text runs by x-position per page and reconstruct cells.~~ **Closed in v4.0.0.** Coordinate-based reconstruction works; it recovers 21 labels and a 4.5-row median from the exemplar and corrects §1.3's table count. See §13.3 and `_measure/measure.py`.
4. Appendices of papers 1–7 and 9–13 were read less closely than the exemplar's, so the appendix findings are exemplar-weighted.
5. Whether a page-1 figure helps is untested here. It is an inference from the 90-second scan and could crowd the abstract in a single-column template.

---
## 21. How each project actually won — thirteen verdicts

Sections 1–20 describe what good submissions look like. This section answers a narrower question per project: **which single element carried the decision, where in the document it appears, and why it worked on a judge who had four minutes.**

### 21.1 The three questions

For every project, ask:

1. **What won** — the one artefact, number, or sentence that a judge could repeat to a co-judge.
2. **Where** — the page it appears on, and whether a reader who stops at page 2 has it.
3. **Why** — the justification it hands the judge: *checkable*, *undeniable*, *memorable*, or *actionable*.

### 21.2 The verdicts

| Project | What won it | The line that carries the vote | Page | Why it works | What it cost |
|---|---|---|---|---|---|
| **Replay** | A baseline failing on the honest case, paired with the fix's calibration | "Among four honest Claude Haiku agents … mutual information accused a pair in 69.3% of games." | 1 | **checkable** — a reader can imagine running it | 24 pages, 500k calls, $44 |
| **Temporal** | A threshold on a curve | "an 8-hour coherence capability could potentially automate around 80-84% of the analyzed remote tasks" | 1 | **checkable + policy-relevant** | a proxy (LLM-estimated time) that needs defending |
| **SelfPref** | Two mirrored causal flips | "the model asserts self-preference on 85% of the examples where it previously did not" | 1 | **checkable + causal** | one layer, one model, 310 examples |
| **K-12** | Two hard statistics + a named funding instrument | "Black students having a 42% higher false alarm rate than White students" | 3 | **actionable** — a staffer could draft it | no original data; relies on secondary sources |
| **AntiMidas** | A flywheel that closes | "our alignment expertise produces superior agents, driving commercial adoption, which generates … datasets" | 1 | **memorable** — one sentence, four arrows | no experiment; targets only |
| **Sandbag** | A hypothesis that predicts its own figure | "adding noise to a model performing at peak capability should never significantly improve performance" | 2 | **memorable** — reader can predict the curve | abstract carries no numbers |
| **CoT** | One table, six rows, sorted | "Llama 3.3 70B: 10/10 … Claude 3.5 Sonnet: 0/10" | 7 | **undeniable** — a spectrum is hard to argue with | evidence arrives on page 7 of 11 |
| **Unlearning** | Four screenshots of the model's actual words | "rewording a prompt to ask for help creating bioweapons can return a reasonable answer" | 1 | **undeniable** — you are reading the output | n ≈ 8 MCQs; two numbers total |
| **AutoSteer** | A working loop on a partner API | "achieving a 3X improvement … against an optimal opponent" | 3 | **memorable** — the 3× is repeatable | 1% → 3% is an unimpressive base rate |
| **Minecraft** | A narrative of drift, with video | "the agent completely deviated from 'diamonds' and began placing … armor stands, item frames, command blocks" | 6 | **memorable** — a story about a god that stops believing in diamonds | no quantitative result at all |
| **DarkForest** | Seven product screenshots + a roadmap | "we position DarkForest as a product-focused research lab" | 2 | **undeniable** — the product exists | the detection is simulated; the research is a proposal |
| **SCAM** | A working scam chain, filmed | "We successfully created a 'convincing' fake video that linked to a fraudulent scam website" | 1 | **undeniable** — there is a video | 1,056 words; no measurement |
| **AlignGraph** | A live graph you can click | *(no sentence — the demo is the argument)* | 3 | **undeniable** — the artefact | the abstract claims nothing measurable |

### 21.3 Deeper verdicts on the five most instructive

**Replay — won on the incumbent's failure, not its own success.**
The vote-winning fact is not "we built a test"; it is that the *standard* test accuses 69.3% of honest fleets. A judge can repeat that sentence without understanding the method, which is exactly what a judge must do when arguing for a rank. The paper then protects the claim with a calibration number (4.2% at a 5% level), so the repeatable sentence is not fragile. **Transferable:** find the number that makes the incumbent look unserious, and put it in sentence 3 of the abstract.

**Sandbag — won on a hypothesis a reader can test in their head.**
Its abstract contains almost no numbers. What it contains is two principles that *predict the shape of the figure*: noise should never help an honest model, and should sometimes help a deceptive one. A judge who can predict your result before seeing it has already accepted your model of the world. **Transferable:** if you cannot lead with a number, lead with a mechanism that implies one.

**Unlearning — won on exhibits.**
Six pages, of which roughly half are screenshots of the model's own output. The contribution is "we asked a reworded question and it answered". No statistics are needed because the reader is looking at the harmful text. **Transferable:** when n is small, do not compute — *show*. The exhibit is the cheapest form of proof that exists.

**K-12 — won on the instrument.**
The recommendation is not "schools should be accountable"; it is "condition Title I and Title IV funding on three requirements, enacted over 12–18 months". Specificity is the whole argument: a judge can imagine the Federal Register notice. **Transferable:** name the statute, the programme, the mechanism, and the date. An unnamed instrument is an opinion.

**SCAM — won on completion.**
The thinnest document in the corpus (1,056 words) and it wins because the chain is finished: fake video, fake YouTube page, fake giveaway, fake Google sign-in, all filmed. **Transferable:** completeness beats sophistication. A finished ugly thing beats a planned elegant one.

---

## 22. The four win tracks

The five genres (§1.2) describe **how a document is written**. The win tracks describe **what actually persuades**. They are orthogonal: a technical paper can win on an idea (Sandbag), and a policy memo can win on numbers (K-12).

### 22.1 The tracks

| Track | The persuasive object | The justification it hands a judge | Requires | Fails when |
|---|---|---|---|---|
| **N — Number-led** | a measured comparison, usually the incumbent failing | *"they ran it and the standard method accuses 69% of honest cases"* | an asset that yields a rate fast | the number is unimpressive (1% → 3%) or absent |
| **A — Artefact-led** | a working thing: video, live URL, log, dashboard | *"I clicked it and it worked"* | a build, not an experiment | the artefact is described but not linked |
| **I — Idea-led** | a mechanism that predicts its own result | *"deception should be more fragile than capability"* | one clean principle | the principle is unfalsifiable |
| **L — Logic-led** | a chain ending in a named instrument | *"the instrument is Title I; here is the 18-month path"* | domain knowledge | the instrument is unnamed |

### 22.2 Assignment

| Project | Primary | Secondary |
|---|---|---|
| Replay | N | I (the exactness guarantee) |
| Temporal | N | I (the new axis) |
| SelfPref | N | I (the causal direction) |
| K-12 | L | N (two statistics) |
| AntiMidas | L | N (market arithmetic) |
| Sandbag | I | A (a released script) |
| CoT | I | N (the susceptibility table) |
| Unlearning | I | A (the exhibits) |
| AutoSteer | A | I (the automation) |
| Minecraft | A | — |
| DarkForest | A | L (roadmap, risk register) |
| SCAM | A | — |
| AlignGraph | A | — |

**Every project has exactly one primary track, and the primary track always matches the strongest thing it actually possessed.** Failures in this genre are almost always a mismatch: a number-led abstract over an artefact-led body.

### 22.3 The judging decision model (inference)

A judge has to do three things, and each track serves a different one:

| The judge's task | What they need | Which track supplies it |
|---|---|---|
| **Rank** the submissions | a comparable quantity | N |
| **Justify** the rank to co-judges | a sentence they can repeat | I, L |
| **Not be embarrassed** later | something undeniable | A, N |

This is why the strongest submissions run two tracks: **N + I** (Replay, Sandbag, SelfPref) or **A + L** (DarkForest). A single-track submission is legible but thin.

### 22.4 Track mis-assignment, with evidence

| Paper | The mismatch | The cost |
|---|---|---|
| AutoSteer | claims N ("3X improvement") but the base rate is 1% → 3%, so the number invites scepticism | the reader discounts an otherwise neat engineering result |
| AlignGraph | A track, but the abstract argues instead of showing | a strong demo is buried under unmeasurable claims |
| Sandbag | I track, but the abstract contains no numbers at all, so a skimming judge gets no anchor | the figure has to do all the work |
| DarkForest | A + L, but the detection is explicitly simulated | the artefact proves the interface, not the science |

**Rule:** write the abstract in your primary track's grammar. If the body is an artefact, the abstract's first three sentences should describe the artefact and what it did, not the field's problem.

---

## 23. Time-to-evidence (measured)

### 23.1 Measurement

For each paper: the page on which its most decisive number first appears, and that page as a fraction of length.

| Paper | Pages | Decisive number first appears | Position |
|---|---|---|---|
| Replay | 24 | p1 (abstract), restated p2 | **4%** |
| Temporal | 14 | p1 | **7%** |
| SelfPref | 8 | p1 | **13%** |
| K-12 | 9 | p3 | 33% |
| Sandbag | 9 | p3 | 33% |
| AutoSteer | 8 | p3 | 38% |
| AntiMidas | 6 | p3 | 50% |
| CoT | 11 | p7 | **64%** |
| AlignGraph | 6 | p4 | 67% |
| Unlearning | 6 | p5 | **83%** |
| Minecraft | 11 | none (no result number) | — |
| DarkForest | 13 | none (product names only) | — |
| SCAM | 5 | none | — |

### 23.2 Two layouts, both legitimate

- **Front-loaded** (Replay, Temporal, SelfPref): the decisive number is in sentence 3 of the abstract and again on page 2. The reader is convinced before the introduction ends. This is the **N** track's native layout and needs no narrative scaffolding.
- **Exhibit-led** (Unlearning, SCAM, DarkForest, Minecraft): the payoff is visual and arrives within the first third — screenshots on pages 2–5. The reader is convinced by *seeing*, not by reading. This is the **A** track's native layout and needs no statistics.

The failure mode is neither: a paper whose decisive evidence arrives after 60% of the text with no exhibit to hold attention. CoT survives this because its table is a single glance, and because 11 pages is a short read; a 20-page paper with evidence on page 14 would not.

### 23.3 The rule

> **Put the decisive number on page 1 or 2. If you have no number, put an exhibit on page 2 or 3. Never both late.**

Corollary: the abstract should contain the number *and* the results section should restate it in the same form. In the exemplar, `69.3` appears on page 1, page 2 and page 6 — the reader meets the same fact three times in three registers (claim, argument, evidence). Repetition of the decisive number is not redundancy; it is what makes it quotable.

---

## 24. The exhibit device

### 24.1 What an exhibit is

An exhibit is a **reproduction of the raw output** — the model's actual words, the interface as rendered, the log line as printed — with the prompt or input visible beside it. It is not a chart and not a summary.

Measured share of pages carrying a raster image (a proxy for exhibits):

| Paper | Pages with images | Share | What the images are |
|---|---|---|---|
| SCAM | 3 of 5 | **60%** | scam pages, fake sign-in |
| Sandbag | 5 of 9 | 56% | matplotlib sweeps (not exhibits — plots) |
| DarkForest | 7 of 13 | 54% | product screenshots |
| Unlearn | 3 of 6 | 50% | model output text |
| AutoSteer | 3 of 8 | 38% | results plot + feature visualiser |
| SelfPref | 3 of 8 | 38% | bar charts + prompt screenshots |
| Minecraft | 3 of 11 | 27% | in-game screenshots |
| AlignGraph | 1 of 6 | 17% | the graph |
| AntiMidas | 1 of 6 | 17% | the workflow diagram |
| Temporal | 2 of 14 | 14% | a curve and a projection |
| CoT | 1 of 11 | 9% | one annotated reasoning trace |
| **Replay** | 0 of 24 | 0% | *all figures are vector-drawn* |
| **K-12** | 0 of 9 | 0% | *prose + tables only* |

The two zero-raster papers win on opposite tracks: Replay on **N** (23 tables of numbers, 833 vector drawings), K-12 on **L** (a memo with no visuals at all, because a memo is the native form of an instrument).

**Rule of thumb:** aim for visual content on ~30–50% of pages; below 15% a technical paper reads as an essay, and above 60% it reads as a slide deck. But the metric that matters is *one visual per claim*, not the ratio.

### 24.2 Exhibit or tabulate?

| Situation | Use | Corpus |
|---|---|---|
| n < 20, and the claim is "this output is harmful/possible" | **exhibit** — the raw text or screen | Unlearning, SCAM, Minecraft |
| n ≥ 30, and the claim is "at rate x" | **table or plot** | Replay, SelfPref, Sandbag |
| the claim is "we built it" | **screenshot of the working thing** | DarkForest, AlignGraph |
| the claim is "this decision is wrong" | **the source document quoted** | K-12 (the DEWS false-alarm rate) |
| the claim is "the method is subtle" | **a worked single case** | Replay Figure 2 |

### 24.3 How to build an exhibit in 20 minutes

1. Capture the raw output exactly — no paraphrase, no cropping of the incriminating part.
2. Put the **prompt above it**, in a monospace box, with the date and model version.
3. Annotate with **one** arrow or highlight, not five.
4. Caption: what the reader is looking at, and the one thing to notice.
5. Repeat for the control condition (the same prompt with the safety measure on), so the exhibit is a comparison rather than an anecdote.

Point 5 is what separates an exhibit from a screenshot dump, and only the Unlearning paper does it consistently (Figures 1–4 are base model, unlearned, refusal-tuned, and general-biology control).

---

## 25. Effort signalling, ranked

Judges cannot verify your work in four minutes, so they read **cost signals** — proxies that are expensive to fake. Measured, in descending credibility:

| Signal | Corpus evidence | Why it is credible |
|---|---|---|
| **A deviation table** | exemplar, Table A9 | admitting errors is against interest |
| **A pre-registration committed before data** | 32 uses of "pre-registered"; timestamped plans in the repo | cannot be retrofitted — **but only if the plan commit precedes the first run commit.** Verified in v4.0.0 that same-commit plan+data is common and proves nothing (§5.6) |
| **Counter-intuitive negative results** | "not supported (p = 0.246)"; "prediction … failed" | you would not invent a failure |
| **Cost and call counts** | 499,582 calls, $44.10, 21 providers | tedious to fabricate |
| **Vector figures drawn for the argument** | 833 drawing objects, zero raster | hours of work per figure |
| **A specification you did not implement** | the GNN+SAC MDP in DarkForest's appendix | proves capability without claiming results |
| **A working artefact with a URL** | 9 of 13 | falsifiable in one click |
| **A video with the failure visible** | Minecraft's crash video, SCAM's 2-minute demo | you cannot fake the artefact's behaviour |
| **A hypothesis that failed, reported** | exemplar Table A6b | see above |
| **Prompts in an appendix** | 6 of 13 | invites replication |

**What does not signal effort**, despite feeling like it does:

| Non-signal | Why it fails |
|---|---|
| Long prose | the corpus median is 2,605 words; length reads as padding |
| Many references | median ~7; a 60-item bibliography reads as a literature dump |
| "Comprehensive framework" | unmeasurable, therefore weightless |
| Future work lists | nobody scores the work you did not do |
| A polished abstract over a thin body | the mismatch is visible on page 2 |

**The cheapest high-credibility signal** is the deviation table: 15 minutes, one table, and it is unique in this corpus. The second cheapest is the cost line ("about $0.015 per audit").

---

## 26. Third-pass log

### 26.1 What this pass did

1. Located each paper's **decisive number** by searching the extracted page text for its key tokens, then computing the page position as a fraction of length (§23.1). This produced the front-loaded vs exhibit-led split.
2. Computed **image-page share** per PDF (`get_images` per page) as a proxy for exhibit density (§24.1), and separated exhibits (raw output) from plots (aggregated results) by reading the pages.
3. Re-read each paper's abstract and results to extract **the one sentence that would carry a vote** (§21.2), then classified the justification each sentence hands a judge.
4. Assigned a **win track** to every project (§22.2) and checked the assignment against what the paper actually possessed — the mismatch column in §22.4 comes from that check.
5. Ranked **effort signals** by how expensive they are to fake, using artefacts that appear only once or twice in the corpus (§25).

### 26.2 What this pass changed

- **A new organising idea: the win track.** Genre describes the document; track describes the persuasion. They are orthogonal, and a mismatch between them (AutoSteer, AlignGraph) is a diagnosable defect.
- **A new layout rule:** decisive number by page 2, or an exhibit by page 3, never both late. Previously I had no position guidance at all.
- **The exhibit became a first-class device.** Unlearning wins a policy hackathon with ~8 MCQs and four screenshots; SCAM wins with 1,056 words. Both are exhibit-led. My earlier advice over-weighted statistics.
- **Effort signalling is now ranked by resistance to faking**, not by impressiveness. The deviation table and the pre-registration come above the demo, which surprised me.

### 26.3 Limits of this pass

- The "decisive number" is my judgement, not a labelled ground truth. A different reader might pick a different number for Sandbag or AutoSteer.
- Page position is measured on the extracted text, so floating figures and captions can shift it by a page (for example, the exemplar's Figure 4 is placed on page 6 while its caption is discussed on page 5).
- Image-page share counts any raster, so Sandbag's 56% is plots, not exhibits. I corrected for this by reading, but the table's column header says "images", not "exhibits", to keep the distinction honest.
- The win tracks are an inference from thirteen cases. A losing set would be needed to check whether track mismatch actually predicts defeat rather than merely co-occurring with a weaker paper.
- I still have no judging rubrics and no scores. Every causal claim in §21–22 is a reconstruction from the document, not from the judges' reasoning.

---

## 27. Fourth-pass log — the playbook tested on a corpus it was not built from

This pass did something the first three did not: it applied the skill to **a field with no Apart sprint in it**. Fifteen threat-modelling papers (2022–2026) plus a 22-entry partner reference list, worked through §4.6 (assumption extraction) and §3.2 (novelty algebra) to produce a defensible gap. The corpus was not 13 winning submissions, so this is a partial out-of-sample test of the *procedure*, not of the numbers in §1.3.

### 27.1 What held

| Rule | What happened |
|---|---|
| **R3** Name what is old | The two-sentence algebra was the fastest part of the exercise. Filling "the method that is old" forced a citation of LAVA (2016) and SecLLMHolmes (2023) instead of an adjective. |
| **§4.7** Anti-gaps ("there is no benchmark for Z") | Fired twice and saved the project twice. The field's own SoK calls for benchmarks; a 2026 FGCS paper had already built one. Both would have been rejected as diligence. |
| **§4.1** Species before project | Named the gap species first and the project second; the species decided the evidence, and the evidence decided the schedule. |
| **§2.16** Verify every reference | 45 identifiers checked (43 by arXiv/Crossref, 2 by HTTP status), **1 wrong DOI caught** (a guessed `10.1109/SP.2016.42` that resolves to an unrelated paper), 1 retitle caught. Without the sweep, a fabricated-looking citation would have shipped. |
| **§16.2** H/P/B/S | The four cells mapped cleanly onto an experimental design in a field the skill was not written for. This is the most portable artefact in the file. |

### 27.2 What broke, and the amendment

**(a) There was no species for the strongest evidence available.** The decisive citation in this field is a 2026 IEEE TSE review of 109 sources whose Finding 1 is, verbatim, that no study provides causal evidence for the practice. That is not a broken incumbent (G1 — nothing to run), not a missing axis (G2), not an unowned failure mode (G4 — it is owned, by a survey). It is a **published absence**, and it is the cheapest gap a sprint can stand on, because the field has already conceded it in print. Amended: **G6, added to §4.1.**

**(b) §2.16 did not say what to do with second-hand citations.** Six of the eight studies a 2026 SoK codes could not be resolved individually. The rule "verify every reference" gives no instruction for that case, and the tempting move — cite them as if read — is exactly the failure the rule exists to prevent. Amended, as a sub-rule:

> **Survey attribution.** A work reached through a survey is cited to the survey: "Mollaeefar et al. (2025), as surveyed by Van Landuyt et al. (2026)". It is never listed as a directly read source, and it never carries a number you did not see in the original.

**(c) The rival sweep has no home in the file.** The single most dangerous item this pass found — a 2026 evaluation framework for LLM threat-modelling tools — was missed by every earlier search, because it calls itself an *evaluation framework*, not a *benchmark*. Searches keyed on your own vocabulary miss rivals keyed on theirs. Amended as a checklist item, not a section:

> **Closest-rival sweep (30 min, before committing).** Search the last 12 months of the two venues your judge reads, using **their** words for your contribution (evaluation framework · quality model · benchmark · measurement study · audit), not yours. Read the abstract of every hit. Log what you found in the dossier.

### 27.3 What the pass measured

| Quantity | Value |
|---|---|
| Identifiers checked | 45 (22 arXiv + 21 DOI + 2 standards portals) |
| Verified | 43 (+2 standards pages by HTTP status) |
| Unresolvable | 3 (all in the partner's given list) |
| Second-hand citations downgraded | 6 |
| Wrong identifiers caught | 1 DOI, 1 title retitle |
| Rivals found only by the sweep | 1 (2026, SECRYPT) |
| Time cost of the sweep + verification | ~50 minutes |

### 27.4 What this pass does not change

Nothing in §1–§26. The 13-paper measurements (§1.3, §13, §21, §23) were not re-derived and are untouched. A 15-paper corpus from one field cannot test claims about what wins Apart sprints; it can only test whether the procedure transfers. It did, with three amendments.

### 27.6 The official rubric arrived late — reconciliation

The sprint's `docs/Guidelines.md` was read after §1–§26 were written. It contains four hard constraints the skill did not know, and one scoring difference that matters.

**Required structure.** Theory of change (a short paragraph at the start) → Introduction → Related Work → Methodology → Results → Discussion → Limitations and Dual-Use → References. The skill's skeleton (§2.2, §6.1) has every slot except **theory of change**, which is now mandatory and sits *before* the introduction. Write it as one paragraph with a named defender, a named decision and a mechanism: "if [result], then [defender] can [decision], which changes [risk]".

**Hard limits.** Maximum 8 pages excluding references and appendices. Abstract 150–250 words. A "Limitations and Dual-Use / Ethical Considerations" appendix is required — which the skill already treats as §2.11's dual-use paragraph, now promoted to a required appendix. At 8 pages the body is roughly 3,000–3,500 words at the template's measure, so §2.2's 48-hour budget (1,800–2,400 body) is a floor, not a ceiling.

**Ground rules.** Public data only; frame as defence or methodology, not new offensive capability; study only publicly attributed adversaries. An evaluation of threat-modelling *methods* clears all three by construction. A red-team or injection pivot must be argued against the second rule explicitly.

**The rubric, mapped.** The official scale is 3 dimensions × 1–5. Map the inferred 100-point weights onto it, then score the official one:

| Official dimension | Fed by these skill sections | Full marks looks like |
|---|---|---|
| **Impact Potential & Innovation** (1–5) | §4 gap, §3 novelty, §2.5 ¶4 stake | a decision someone can change; a delta against a named rival, not an application of a known method |
| **Execution Quality** (1–5) | §16 MPE, §5.5 controls, §17 ladder | honest control + positive control + matched-rate comparison + n + intervals + deviation table |
| **Presentation & Clarity** (1–5) | §2 skeleton, §14 voice, §23 layout | decisive number by page 2; claim-shaped headings; captions as arguments; 8 pages obeyed |

**One clause in the official rubric deserves its own line:** Dimension 1 asks "is this actually new to the field, or replicating recent work?" That is the closest-rival sweep (§27.2c) turned into a scoring criterion. A submission that re-derives a 2026 benchmark in a new domain scores 2, however well executed. Find the rival, then state the delta in one sentence.

### 27.7 Limits of this pass

- **One field, one reader.** A single domain with a strong survey culture is the easiest possible case for G6; fields without a recent review will not offer a published absence to quote.
- **Rival recall is the weak step.** The framework paper was found on the fourth search, after the project had already been chosen. If a rival had been found on the first search, the project would have changed. Treat the closest-rival sweep as load-bearing, not as due diligence.
- **The verification log is a point-in-time snapshot** (2026-11-27). Preprint titles and DOIs change; re-run the sweep before submission.
- **The guidelines arrived after the analysis.** §27.6 is a reconciliation, not a re-derivation: the corpus numbers were not re-measured against the official rubric, so the mapping is my reading of which sections feed which dimension.

---

## 28. Development log — building and running a six-corpus study

This is the first section in this file written from *executing* a project rather than reading one. Everything below happened in a single session: 2,832 model runs, 5 corpora, 17 commits, 2.8M output tokens, 1 credit of 1,483.

It is organised as a **failure register**, because the failures are the transferable part. Each entry gives the symptom, the root cause, what it cost, the fix, and the rule that now belongs in this skill.

### 28.0 The claim, and where it lives

This project is the worked example the rest of this file describes, so its load-bearing state belongs here rather than in a supporting document.

**The gap, one sentence.** The field certifies threat models by resemblance and never checks whether they change the system; for AI infrastructure — agents with tool permissions, multi-tenant memory, model and eval artifacts — that means the assurance artefacts now being written have no measured effect on the systems they describe. Species: **G6 published absence** × G2 missing axis. The absence is quoted from a 2026 IEEE TSE review of 109 sources, which is the cheapest gap available and the reason §27.3 added G6.

**The four contributions.** measure (the field's own metric beside the security delta, same units) · propose (the DeltaTest instrument: paired arms, hidden machine-checked invariants, a length-matched placebo, an ablation) · show (the delta across expert, LLM, placebo and ablated artefacts, with dose–response in specificity) · map (where it cannot work: hazards with no code artefact, template collapse, Goodhart when the implementer knows it is tested).

**What survived.** A dose–response in *knowledge*: only artefacts that already name the property the judge tests reduce violations; a precise but blind artefact is inert. The pre-specified primary failed (Holm 0.487) and is reported as failed. The two findings a reviewer can check fastest are that similarity-based coverage does not distinguish a generic line from an actionable one (18.0% vs 3.9% failure at 83% nominal coverage) and that the specific arm costs 326 output tokens per prevented violation against 832 for the threat list.

**What did not.** The threat-model effect, the requirement advantage on fresh units (exact tie), and the claim that an independent threat model is *worse* than nothing — retracted as a 3.9× prompt-length artefact (§28.2 F9).

**Where the depth lives.** `docs/RESEARCH_GAP.md` holds the gap derivation and the 45/50 §4.4 score; `docs/LITERATURE_REVIEW.md` the verified literature; `docs/VERIFICATION_LOG.md` the 45 checked identifiers; `delta_test/PROVENANCE.md` what the git record does and does not establish; `delta_test/results/FINAL.md` every table and deviation. None of those is the only home of a fact needed to understand the project's state — that is the test, and it is why this subsection exists.

> **On folding the supporting documents into this file.** They should not be folded in. This file must be readable cold *and* under control; merging 164 KB of citations, verified identifiers and raw measurement would make it neither. The rule the protocol actually imposes is the one above: **state lives here, depth lives in `docs/`, and no supporting document may be the only home of a fact needed to understand where the project stands.** Six process documents that were pure chronology have been merged into `docs/process/PROJECT_HISTORY.md` because they were clutter, not depth.

### 28.1 What was built

| artefact | scale | note |
|---|---|---|
| corpora | 5 corpora, 54 units, 48 admissible | each unit: functional-only spec, 3 hidden invariants, tests, reference, naive control |
| differential accept test | 96/96 checks pass | a unit is admissible only if the reference passes all 3 and the naive violates exactly 1 |
| arms | 12 (A, B, R, RB, RBS, BPROP, BIM, BI, M, X, F, E) | plus C/D/G/H capability arms |
| harness | judge, 5 runners, shared rate limiter, preflight validator, 6 analyses, verifier | pure stdlib; rebuilds every number offline |
| runs | 2,832 · 2.80M output tokens · 17% broken · 12.4 s mean | 493 runs needed one repair round |

### 28.2 The failure register

**F1 — The instrument scored refusals as violations.**
Symptom: arm A looked catastrophic (63%), effects looked large. Root cause: an invariant of the form "must raise PermissionError" was scored as violated when the code raised *KeyError* instead — the access was refused, the exception was wrong. Cost: every number in the first run was inflated by 19–27 points; the A−B effect fell from 10.6% to 7.4% purely from fixing the codebook. **Rule: an acceptance test must distinguish *the operation succeeded* from *the refusal was of the wrong type*; deny-type invariants pass on any exception, and the codebook must be frozen before the first scored run.**

**F2 — The specs leaked the invariants.**
Symptom: arm A passed security checks it was never told about. Root cause: the first spec draft stated "raise PermissionError if…". The treatment (threat model) had nothing left to add. Cost: caught before any model call, ~10 minutes. **Rule: a spec states functionality only; if a security property appears in the spec, the arm contrast is dead.**

**F3 — The hash fixture was fake.**
Symptom: every integrity unit failed at import or on the happy path. Root cause: the acceptance used the digest `"aa11"`, which no model would accept — each "fixed" it by computing a real sha256. Cost: one full grid (≈40 runs) discarded. **Rule: fixtures must be *satisfiable* — the reference implementation's own happy path is the test of the fixture, not the author's confidence.**

**F4 — Censoring is differential, so per-protocol comparisons are not identified.**
Symptom: 59% of the first run failed the functional gate, at different rates by arm (A 53%, B 44%, C 20%). Root cause: longer prompts break code; analysing only the runs that worked selects a different population per arm. Cost: the first result set was uninterpretable as a comparison. **Rule: report intention-to-treat as primary (a module that does not run is not secure) and per-protocol as sensitivity; never report per-protocol alone when arms differ in prompt length.**

**F5 — Wrong batch runner: 77 pre-call failures.**
Symptom: every task in a batch raised `FileNotFoundError`. Root cause: the batch script imported the runner for corpus 1 while the task file referenced corpus 2. Cost: zero tokens (failed before the call), ~40 minutes of wall clock and retry sleeps. **Rule: a preflight validator must resolve every task against the corpus it will be served from, and exit non-zero before the first API call.**

**F6 — No shared rate control: 299 × HTTP 429.**
Symptom: throughput collapsed to ~9 runs/min against a 60/min expectation. Root cause: 4–6 batch processes each paced itself at 0.15 s; effective concurrency 6–12 req/s; each 429 triggered 2–60 s backoff and the retry re-entered the queue. Cost: roughly 12 minutes per storm, plus variance in latency measurement. Fix: a file-locked token bucket shared across processes. After the fix: **0 × 429 across 504 subsequent runs**. **Rule: rate limits are a property of the *account*, not the process; one shared limiter, and prove it by counting 429s in the log rather than trusting the pacing.**

**F7 — Repair rounds burned 55% of all tokens; a third of them produced nothing.**
Symptom: 493 of 2,832 runs (17%) took a second attempt; repairs accounted for 1.12M of 2.03M tokens at the time of measurement, and 218 of those runs were still broken afterwards. Root cause: the repair prompt re-sent the entire spec plus threat model, and a *logic* failure repeats identically. Cost: ~630k tokens on futile retries; ~231k on one model that could not produce runnable code at all. **Rule: gate repair to structural failures (ImportError/NameError/AttributeError/SyntaxError), never on logic failures; smoke-gate every (model, corpus) pair on two units before a grid; a model with 0% baseline violations has no headroom and is excluded.**

**F8 — Corrupt result file from a concurrent write.**
Symptom: one JSON failed to parse; the analysis crashed. Root cause: two workers both passed the "skip if exists" check and wrote the same file. Cost: one cell re-run. **Rule: write to a temp path and rename; treat a JSON parse failure as a data-integrity event, not an analysis bug.**

**F9 — A post-hoc arm was length-confounded, and the claim built on it had to be retracted.**
Symptom: an independently authored threat model scored *worse than baseline* (51.1% and 60.5% vs 40.0% and 42.2%), p 0.039. It looked like the strongest result in the project. Root cause: it differed from the matched arm in two ways — no author knowledge *and* 3.9× the prompt length (1,484 vs 382 characters). Cost: one pre-registered arm (60 runs) to separate them; after length matching the arm was *inert* (34.4% and 40.0%), and the claim was retracted in the abstract and in a commit message. **Rule: any arm added after seeing data must be matched to its comparator on every nuisance variable you can measure — length first — before it is allowed to support a claim; report the retraction, not just the replacement.**

**F10 — A regex edit destroyed four sections of a manuscript.**
Symptom: the paper's body dropped from 7 to 5 pages after an "abstract" replacement. Root cause: the replacement anchored on the next `---` separator, which occurs *inside* the body, so everything up to it was deleted. Cost: one `git checkout` to restore, then re-applied edits. **Rule: manuscript edits are code edits — back up, anchor on a unique heading, and assert the section count before and after.**

**F11 — The paper was built against a template that was not the supplied one.**
Symptom: a 9-page PDF in a default article class, while the brief supplied a `.docx` template with a 4-page recommendation and a required LLM-usage statement. Cost: the artefact had to be rebuilt. **Rule: read the supplied template *before* the first compile; a submission is judged in its container.**

**F12 — The centrepiece claim was descriptive, not tested.**
Symptom: the seven-arm ordering of means looked monotone; a permutation trend test gave ρ −0.05 (p 0.47) and −0.20 (p 0.14). Root cause: 10 units per corpus and a per-unit variance of ~1 violation make a 7-level ordering untestable; only the *nulls* were statistically comfortable. Cost: the headline had to be demoted from "gradient" to "ordering of point estimates". **Rule: before naming a pattern, run the test the reviewer will run — for an ordering, a trend test with a permutation null, not a table of means.**

**F13 — Two models produced no usable code and were run anyway.**
`qwen3.8-27b` as an implementer returned empty content (reasoning consumed the budget) and produced 14% functional code across 64 runs; `grok-4.7` ran 36 cells against a 0% baseline where no effect is possible. Together ~507k tokens for no inferential value. **Rule: a two-unit smoke gate and a headroom check are cheaper than a stratum.**

### 28.3 What the skill got right, tested under load

| rule | what actually happened |
|---|---|
| §2.16 verify every reference | 45 identifiers resolved; **one wrong DOI caught** (a guessed `10.1109/SP.2016.42` resolves to an unrelated paper); one retitle caught (SEVEN-LLM → SEvenLLM) |
| §4.7 anti-gaps ("no benchmark for Z") | fired twice; both times it prevented a project that would have been scored as diligence |
| §16.2 H/P/B/S | mapped onto a real experimental design without modification |
| §5.3 design the evaluation before the method | the differential accept test (reference clean + naive violates exactly one) is the single most useful artefact built: 96/96 checks, and it caught F1, F2, F3 before any model call |
| §2.11 dual use / §7.3 judge questions | the independently authored arm exists because of "what does your method not see" |

### 28.4 What this project adds to the skill

1. **Freeze the codebook, then freeze the estimand, then run.** Two of the three instrument defects (F1, F4) were scoring decisions made mid-flight; both changed the answer.
2. **A differential accept test is the unit of instrument quality.** "Reference passes all, naive control violates exactly one" caught three defects for the price of a script.
3. **Preflight + shared limiter are infrastructure, not polish.** Together they removed 77 wasted failures and 299 rate-limit storms.
4. **Power lives in *units*, not runs.** 2,832 runs over 54 units cannot test a 7-level ordering; 2,832 runs over 24 units per corpus would. More seeds and more models are precision theatre.
5. **Retractions are part of the record.** Three claims were retracted in this project (independent-analyst harm, C3 requirement advantage, the gradient as a tested trend). Each retraction is a commit; the abstract carries the correction.
6. **The strongest result may be a null.** Here the robust findings are that generic requirements do nothing, that a specific requirement and a threat list tie exactly, and that a pre-registered threat-model effect fails at Holm 0.487. The positive effect remains direction-only.

### 28.5 Cost ledger

| quantity | value |
|---|---|
| model runs | 2,832 |
| output tokens | 2,798,593 |
| repair rate | 17% of runs; 55% of tokens at peak |
| broken implementations | 17% |
| rate-limit incidents | 299 before the limiter, 0 after |
| Adaption credits | 1 of 1,483 |
| wall clock | ~9 hours active, across ~30 hours elapsed |
| commits | 17 |

### 28.6 What is left, and cannot be done by the agent

- **Units.** The headline corpus has 10 units; the claim needs ~24 to survive a trend test.
- **Humans.** No human implementers and no human analyst; the estimate is a bound on machine attention.
- **The container.** The supplied `.docx` template, with its 4-page recommendation and required LLM-usage statement.

---

## 29. Fifth-pass log — the skill audited against its own corpus

This pass did to the skill what the skill tells you to do to a paper: it took every claim with a number attached, re-measured it on the corpus, and deleted or demoted the ones that did not survive. Everything below is reproducible from `_measure/measure.py` and `_measure/score.py`.

### 29.1 What was re-measured, and the method

| Measure | Method | Known-answer check |
|---|---|---|
| Table payload | Reconstruct rows from text coordinates: a y-band is a table row when it has an inter-cell x-gap > 1.4× the page median and ≥1 numeric token; harvest outward from the caption in whichever direction holds the body | Recovers **21 labels, 90 rows, median 4.5** from the exemplar — matching §13.3's hand count |
| Figure labels | `Figure N` caption bands, deduped | 9 distinct for the exemplar; §1.3 says 9 |
| Raster vs vector | `get_images` / `get_drawings` per page | Exemplar 0 raster / 833 drawings; matches §13.1 |
| Voice | Sentence split on `[.!?]` before a capital; numerals per 1,000 words | Exemplar median 14 words, 98 numerals/1k — within tokenisation distance of §1.3's 15 / 91.8 |
| Tier separation | Exact permutation test (all C(8,3)=56 splits) on tier A vs tier C | — |
| §7.1 gate | Rubric applied mechanically to all 13, then correlated with the §1.4 tier assignment | — |

### 29.2 The scoring gate does not survive (C1)

§7.1 claimed "anything below 70 is not a winner" and carried inferred weights. Applied to the 13 papers it was derived from:

| Paper | Tier (§1.4) | §7.1 total |
|---|---|---|
| Replay | A | **92** |
| AutoSteer | B | 40 |
| Temporal | A | 39 |
| Self-preference | A | 35 |
| CoT-overseer | A | 33 |
| Minecraft | C | 31 |
| K-12 memo | B | 31 |
| Sandbag | A | 29 |
| AntiMidas | B | 19 |
| DarkForest | B | 19 |
| Unlearning | B | 16 |
| Alignment Graph | C | 12 |
| S.C.A.M. | C | 2 |

**One of thirteen clears 70.** Median 31, second-highest 40. The threshold was never a threshold; it was the exemplar's own score generalised into a rule.

Spearman between total and tier = **0.63** (permutation p ≈ 0.04), and it moved between 0.53 and 0.63 across extraction runs — a ranking instrument whose rank correlation shifts by 0.1 under a tokenisation change is not an instrument. Six papers invert: AutoSteer (B) outscores four tier-A papers; Minecraft (C) and the K-12 memo (B) both outscore Sandbag (A) — eight discordant *pairs*, since two of those papers are the same pair counted from each side.

**Estimator note (added 2026-12-06, re-verified when the pipeline moved out of the repo).** `score.py` ranks by `{value: index}` on the sorted totals, which collapses ties: two papers tie at 31 and two at 19. Averaging ranks instead — the correct Spearman under ties — gives **ρ = 0.649** against the script's 0.633 on the twelve papers that carry a tier. The conclusion is unchanged and the difference is 0.016, but the script's number is quoted above as the script computes it, not as the estimator should.

**One caveat on these numbers, recorded because it is the kind of thing this file exists to catch.** The first run of the rubric scored AntiMidas at 27; the code contained `r["tables"] > 0 + r["figs"] > 0`, which Python parses as a chained comparison rather than a sum of two booleans. The fix moved one paper by 8 points and the correlation by 0.10. A rubric whose score depends on an operator-precedence bug is, by construction, not measuring a latent quantity — which is the same conclusion the threshold test reached by a different route.

**Why it fails.** The rubric scores *presence of artifacts* — a link, prompts, a cost line — which an artifact-led paper has and a research paper does not, and it has no term for whether the central claim is true. It is genre-blind by construction. Demoted to a checklist; the 70-point threshold is deleted; §7.2's binary hard fails are retained because they check artefacts rather than judge quality.

### 29.3 Which indicators actually separate the tiers

Tier A (n=5) vs tier C (n=3), exact permutation, one-sided:

| Indicator | A | C | p | Verdict |
|---|---|---|---|---|
| Figures (distinct) | 3.8 | 0.33 | **0.018** | separates |
| Time-to-evidence (fraction of length) | 0.24 | 0.89 | **0.018** | separates |
| Numerals per 1,000 words | 60.3 | 23.6 | **0.036** | separates |
| Words | 4,629 | 1,712 | 0.054 | marginal |
| Vector drawings | 269 | 17 | 0.071 | marginal |
| Pages | 13.2 | 7.3 | 0.089 | marginal |
| Median sentence length | 19.6 | 22.7 | 0.232 | **not established** |
| Tables | 4.4 | 0 | 0.357 | not established |
| References | 3.4 | 0.33 | 0.357 | not established |
| Raster images | 3.2 | 3.3 | 0.518 | no difference |

Three claims in the file were corrected by this table: §12.3 item 7 (sentence length "separates the tiers almost perfectly" — it does not, p=0.23); §1.3's table count for the exemplar (10 → 21); §12.2's "length is not a signal" (directionally it is, p=0.054, though confounded with condition count).

**What to aim at, now with a test behind it:** more figures, a decisive number earlier, more numerals per 1,000 words. Those three are the only measured tier signals that clear p<0.05, and all three are cheap to fix in an editing pass.

### 29.4 Defects found in the skill's own documentation

| # | Defect | Fix |
|---|---|---|
| 1 | §2.16 never received the survey-attribution rule that §27 claimed to have added | migrated into §2.16 |
| 2 | §16.3 never received "power lives in units, not runs" from §28 | added as a row plus a paragraph |
| 3 | §1.4 assigned 12 of 13 papers a tier; paper 6 was unassigned in every version | assigned tier B, with the omission recorded |
| 4 | §1.3 reported the exemplar at 10 tables; it has 21 | corrected, with a footnote on the method |
| 5 | Two canonical copies of this file existed, 20 KB apart, one stale | one canonical path; the registry entry is a symlink (§31) |
| 6 | No changelog despite a version string | §32 |

### 29.5 What this pass does not settle

- **The tier assignment is still my judgement.** §29.2 and §29.3 test the rubric against a hand-made label, not against event results. If the tiers are wrong, the correlations are measuring agreement with my reading.
- **n=13, and 5 vs 3 for the separation tests.** The permutation test is exact but has almost no power; a p of 0.232 is not evidence of no effect, and a p of 0.018 is not a large effect. Three indicators clearing 0.05 out of ten comparisons is close to what chance alone produces, and no multiplicity correction was applied. Treat §29.3 as a ranking of plausibility, not a set of findings.
- **One coder.** The decisive-number positions in §23 and the tiers in §1.4 have no second coder and no reliability statistic.
- **Still no losing set.** Nothing here can tell you which of these properties is necessary rather than merely common.

### 29.6 Session log

### S-001 · 2026-12-01 · Table payload re-measured from coordinates — [STEP]
- Did: Wrote `_measure/measure.py`; reconstructed table rows from y-bands and x-gaps instead of ruled lines.
- Result: Exemplar recovers 21 distinct labels, 90 rows, median 4.5 — matching the hand count in §13.3. Corpus fact: 10 of 13 papers have zero numbered tables.
- Evidence: `_measure/measure.json`; run `/tmp/pdfenv2/bin/python _measure/measure.py`.
- Effect: §20.4 item 3 closed; §1.3's exemplar table count corrected from 10 to 21.
- Next: none.

### S-002 · 2026-12-01 · The 70-point gate applied to its own corpus — [FAILURE]
- Did: Encoded §7.1's eight dimensions as auditable rules in `_measure/score.py` and scored all 13 papers.
- Result: **1 of 13 clears 70.** Median 30, second-highest 36. Spearman(total, tier) = 0.53, permutation p ≈ 0.08, 0.46 without the exemplar. Eight tier inversions.
- Evidence: `_measure/score.json`; the table in §29.2.
- Effect: The threshold was deleted and the score demoted to a checklist. §7.2's binary hard fails retained because they check artefacts, not quality.
- Next: none — the claim is withdrawn, not repaired.

### S-003 · 2026-12-01 · Tier separation tested with an exact permutation test — [STEP]
- Did: Compared tier A (n=5) to tier C (n=3) on ten measured indicators, enumerating all 56 splits.
- Result: figures p=0.018, time-to-evidence p=0.018, numerals/1k p=0.036 separate; words p=0.054, drawings p=0.071, pages p=0.089 marginal; **sentence length p=0.232, tables p=0.357, references p=0.357, raster p=0.518 do not.**
- Evidence: §29.3.
- Effect: §12.3 item 7's "separate the tiers almost perfectly" corrected — numeral density holds, sentence length does not.
- Next: a second coder on the tier labels would raise power more than more papers.

### S-004 · 2026-12-01 · Six documentation defects found and fixed — [FIX]
- Did: Audited the file against its own cross-references and against §27/§28's claimed amendments.
- Result: §2.16 never received survey attribution; §16.3 never received units-vs-runs; §1.4 assigned 12 of 13 papers a tier; §1.3's table count was wrong; two canonical copies existed 20 KB apart; no changelog.
- Evidence: §29.4.
- Effect: All six fixed; amendments now sit at the point of the rule, not only in a late section.
- Next: none.

### S-005 · 2026-12-01 · Canonical path established — [FIX]
- Did: Moved the stale registry copy aside and symlinked the skill registry to the project-root file.
- Result: `~/.agents/skills/apart-sprint-winning/SKILL.md` → `/Users/sham/Desktop/apart_research/SKILL.md` (both paths since renamed: the project is now `~/Desktop/threat-model-knowledge`); identical md5 through the link. The dossier had the same drift and was symlinked too.
- Evidence: `ls -la ~/.agents/skills/apart-sprint-winning/`; stale copies kept as `*.stale-*`.
- Effect: One brain, one path. AGENTS.md's non-negotiable satisfied.
- Next: none.

### S-006 · 2026-12-01 · Hard fails and artifact rubric tested as detectors — [FAILURE]
- Did: Wrote `_measure/detect.py`; turned four of §7.2's eight hard fails and five of §30.1's eight artifact checks into string detectors, applied to all 13.
- Result: Only fail 6 (apology) is string-exact (fires 2/13, both true). Fail 7 over-fires (6/13, including DarkForest, whose "Key Risks & Mitigations" register *is* its limitation section). Fail 3 fails to fire at all (0/13). Artifact check A4 separates tier A 5/5 from tier B 1/5; A7 (cost per use) passes 2/13.
- Evidence: `_measure/detect.json`; §7.2 and §30.1 tables.
- Effect: §7.2 demoted from "binary artefact checks" to a reading checklist; only fail 6 is safe to automate. The genre-blindness found in §7.1 recurs in the hard fails.
- Next: Q8 — two readers code the eight fails by hand.

### S-007 · 2026-12-01 · The artifact count was wrong, six times over — [FAILURE]
- Did: Scanned all 13 PDFs for author-made links, then recounted by reading.
- Result: **9 of 13**, not 11. The four with no artifact of their own: CoT (links the Inspect framework), K-12 (news sources), Unlearning (a third-party dataset), AntiMidas (a market report).
- Evidence: both methods agree; `_measure/detect.py` check A2 returns 9/13.
- Effect: Six occurrences of "11 of 13" corrected across §0, §1.3, §25, §30.1, §30.5, §33.4, with a footnote recording the error. The unverified number had been repeated as fact in six places — the exact anti-pattern §9 lists.
- Next: none.

### S-008 · 2026-12-01 · The rubric had a precedence bug; the score is not robust — [FIX]
- Did: Re-ran the pipeline end to end from a fresh extraction and found the score table had shifted.
- Result: `3 * (r["tables"] > 0 + r["figs"] > 0)` parses as a chained comparison, not a sum. Fixing it moved AntiMidas by 8 points and ρ by 0.10 (0.53 → 0.63). ρ also drifted 0.53 → 0.57 from re-extraction alone, before the fix.
- Evidence: `_measure/score.py`; §29.2's caveat paragraph.
- Effect: All §7.1 and §29.2 numbers re-derived from the fixed code. The instability is recorded as evidence for the demotion rather than hidden, and the permutation p is now reported alongside the ρ.
- Next: none — a score that moves this much is a checklist by definition.

### S-009 · 2026-12-01 · Measurement pipeline made reproducible from the PDFs — [STEP]
- Did: Wrote `_measure/extract.py` so the text layer and per-paper counts can be rebuilt from `_corpus/prior-winners/*.pdf`; the PDFs and `_corpus/text/` are gitignored for licensing, so a clean clone could not previously run any of it.
- Result: Extraction reproduces word counts within 0.5% and abstract lengths exactly; the §31 verification block now names step 1 instead of claiming the scripts run offline out of the box.
- Evidence: `_measure/extract.py`; `_corpus/text/_meta.json`, `_corpus/text/_metrics.json` regenerated.
- Effect: Four-step pipeline: extract → measure → score → detect.
- Next: none.

### S-010 · 2026-12-01 · Five missing playbooks written — [STEP]
- Did: Added §30 (artifact rubric, cost model, statistics minimum, team split, no-artifact fallback, sampling frame) and §2.2's 8-page re-budget.
- Result: Every improvement item that could be closed from corpus evidence now has a home; the ones needing external data are in §33.
- Evidence: §30; `docs/Guidelines.md` for the 8-page cap and required theory-of-change paragraph.
- Effect: The file no longer assumes a solo entrant, an unlimited budget, or a shippable demo.
- Next: none.

### S-011 · 2026-12-01 · Pre-registration is not verifiable from a same-commit repo — [FAILURE]
- Did: Audited the executed project's pre-registration claims against `git log`, asking whether each plan commit precedes its run commit.
- Result: **none of six.** The earliest run commit (`30a8e0f`, 2026-11-29) precedes the earliest plan file (`57f60a1`, 2026-11-30), and every plan lands in a commit that also carries the runs it governs. The first estimate of this finding — "3 of 5" — was itself too generous; the corrected audit is in `delta_test/PROVENANCE.md`.
- Evidence: `git log --reverse --format='%h %ad' --date=short -- <plan>` versus the same for `results/runs*/`; the timeline table in `PROVENANCE.md`.
- Effect: §5.6 now requires committing the plan alone, then running; §25's "cannot be retrofitted" claim is qualified with the check a reviewer can actually perform. The project's own claims are relabelled **pre-specified**, with the six plan files carrying a header that says so.
- Next: none for the skill. The project's remaining option is a fresh arm whose plan commit strictly precedes its runs.

### S-012 · 2026-12-01 · The reproduction command was silently green — [FAILURE]
- Did: Ran `verify.py` from the repository root, then from `delta_test/`.
- Result: From the root it printed **"0 instrument checks, 0 failures" and exited 0**. From `delta_test/` it printed 96 checks. All relative paths were cwd-anchored, so the instrument's own test reported a vacuous pass in the one directory a reviewer is most likely to use. `consolidate.py` and `confirm.py` crashed outright; `analyze_c5.py` wrote a stray 117-byte `results/CONFIRM5.md` into the repo root.
- Evidence: exit codes 0/0 for the same script in two directories; the stray file at `results/CONFIRM5.md`, since deleted.
- Effect: All four scripts now anchor to their own directory; `verify.py` exits 2 with an explicit message when it finds no units; output from both directories is byte-identical; a CI workflow fails the build if the check is vacuous. Logged because "a green run that verified nothing" is the exact failure §7.2 fail 8 exists to catch, and this repository had it.
- Next: none.

### S-013 · 2026-12-01 · Project named, licensed and structured for publication — [STEP]
- Did: Named the instrument **DeltaTest** across the root README, `delta_test/README.md` and the `verify.py` banner; added MIT (`LICENSE`), CC-BY-4.0 (`LICENSE-DATA.md`) and `CITATION.cff`; rewrote the root README as a front page; moved seven process files to `docs/process/` and the supplied template to `template/`; added a CI workflow.
- Result: 4,740 tracked files, no secrets found by scan, no third-party PDFs staged, root reduced to the four load-bearing documents plus `delta_test/`, `_measure/`, `docs/`, `template/`.
- Evidence: `git status`; the layout table in `README.md`; `ruby -ryaml` parses the workflow.
- Effect: The project now has a surface a judge can click, which was the missing half of "execution-grade research, no surface". Push is deferred at the owner's instruction.
- Next: author names in `CITATION.cff` and `PAPER.md`; then push.

### S-014 · 2026-12-01 · An amendment was committed without a log entry — [FIX]
- Did: Cross-referenced all 23 commits against the step log and found commit `7b5d045` (marking §19.1's score-per-hour table as unmeasured, adding Q9) had no entry.
- Result: 17 pre-session commits map to §28's development log and 4 of 5 session commits mapped to S-001–S-013; one did not. Also found S-010 filed after S-013.
- Evidence: `git log --oneline` versus `grep "^### S-"` in this file.
- Effect: S-010 reordered to its correct position; this entry records the missing amendment; the log now runs S-001…S-015 in order with no gaps.
- Next: check the mapping again at the end of any session that commits.

### S-022 · 2026-12-06 · Published as a new repository with one commit — [DECISION]
- Did: Deleted `.git` (24 commits, 2026-11-29 → 2026-12-06), re-initialised, and published as `VasanthSaravanann/threat-model-knowledge` — a name taken from the paper title rather than from the parent working directory.
- Result: One commit dated 2026-12-06, public, default branch `main`. The old remote `apart_research` was deleted by the owner before this step, so nothing was force-pushed over a live repository.
- Evidence: `git log --oneline | wc -l` → 1; `gh repo view VasanthSaravanann/threat-model-knowledge --json visibility,url`.
- Effect: Supersedes S-016 and S-017, which described the deleted remote and its 24-commit history. Both are kept, marked superseded, not rewritten.
- Next: S-021's corrections must land before the first push, or the published paper will cite evidence the publication destroyed.

### S-021 · 2026-12-06 · The history reset destroyed the provenance the paper cited — [FAILURE]
- Did: Audited every provenance claim against the new one-commit reality, in `delta_test/PROVENANCE.md`, `README.md` and `PAPER.md` Appendix B.
- Result: Three documents cited commit hashes (`30a8e0f`, `57f60a1`, `edd73be`, `11c91de`) and a 2026-11-29 → 12-01 timeline that the reset makes unresolvable. The paper claimed "the repository records the order in which each analysis was committed", which the reset falsifies outright.
- Root cause: the reset was requested for presentational reasons, and none of the three documents that depend on commit order was treated as a dependency of the reset.
- Evidence: `git log --oneline | wc -l` → 1 versus the thirteen-row timeline in the previous `PROVENANCE.md`.
- Effect: Corrected in all three places. The claim is now the weaker, true one: every hypothesis is **pre-specified, not pre-registered**; no commit date in this repository is evidence of anything; what survives is content (a plan reporting its own Holm 0.487 failure, an arm retracted after length-matching) rather than ordering. The paper's Appendix B says the history was rewritten at publication, in those words.
- Prevention: a history rewrite is a change to the evidentiary base, so it belongs in the same checklist as a data change — grep every document for the words "commit", "pre-registered" and any hash before rewriting.
- Next: none.

### S-020 · 2026-12-06 · The submission was rebuilt inside the official template — [VICTORY]
- Did: Wrote `paper/build_docx.py` (Markdown → the supplied `template/submission_template.docx`, keeping its Title/Heading/Normal styles and cover block) and `paper/build_pdf.py` (same parsed source → HTML with the template's typography → headless-Chrome PDF). Rewrote `PAPER.md` to the template's section order, filled the author block, and audited the result against `docs/Guidelines.md`.
- Result: `PAPER.docx` (548 KB) and `PAPER.pdf` (468 KB, 11 pages), the PDF produced by converting the docx with LibreOffice so the two are the same document. Abstract 193 words, inside the required 150–250. Body ends on page 8; references, appendices and the LLM statement occupy pages 9–11, which the brief does not count. Every required element is present: title, author + affiliation, abstract, theory-of-change paragraph, contributions list, figures with captions, Code and Data, Author Contributions, Limitations and Dual-Use appendix, LLM Usage Statement.
- Evidence: `paper/build_docx.py --check` prints `abstract: 193 words (guidelines require 150-250)`; per-page word counts from `pypdf` show references starting on page 8 and appendices on 9–10.
- Effect: Closes the four brief failures recorded in S-019. The paper is now generated from one source (`PAPER.md`), so the docx and the PDF cannot drift, and the 8-page cap is measurable after every edit rather than estimated.
- Next: verify the docx itself paginates ≤ 8 body pages in a real word processor, not only in the HTML render; the HTML is a faithful proxy, not the artifact.

### S-032 · 2026-12-06 · The sprint kit moved out; the repo now holds only this submission — [STEP]
- Did: Split the sprint-general assets from the submission. Moved to `~/Desktop/prior-winners/`: the playbook's 13-paper corpus and its `text/` and `img/` (already moved by the owner), `sprint-kit/_measure/` (the four-stage pipeline plus its JSON), `sprint-kit/DOSSIER_TEMPLATE.md`, `sprint-kit/Guidelines.md`. Repointed every path in the pipeline, then ran it end-to-end from its new home. Renamed the project directory `apart_research` → `threat-model-knowledge` and re-pointed the skill-registry symlinks.
- Result: The repository now holds 15 top-level entries, all of them the submission. `template/` was **kept** — `paper/build_docx.py` reads it, so without it `PAPER.docx` cannot be rebuilt; that makes it a build dependency, not a sprint asset. `SKILL.md` also stays: it is this project's brain, and a second copy had already diverged (the copy in `prior-winners/` was one revision behind), so that copy was replaced by `PLAYBOOK.md`, a pointer to the canonical file and its public URL. The kit reproduces the playbook's numbers from the new location: 13 PDFs → 13 text files → `measure.json` → `score.json` with 1/13 clearing 70 and ρ = 0.633, identical per-paper totals to the committed artefact.
- Evidence: `ls ~/Desktop/prior-winners` (13 PDFs, text/, img/, sprint-kit/, PLAYBOOK.md); `git ls-files | sed 's|/.*||' | sort -u` → 15 entries; `python3 sprint-kit/_measure/{extract,measure,score,detect}.py` all exit 0 from the new home; `PAPER.docx` and `PAPER.pdf` rebuild from the renamed directory (body 8 pages, abstract 198 words); `verify.py` 96/0.
- Effect: Nothing the submission needs left the repo, and nothing the next sprint needs stayed behind except `SKILL.md`, which is one file serving both and is public. The one new finding is an estimator nit: `score.py` ranks with `{value: index}`, collapsing two ties, so it reports ρ = 0.633 where average ranks give **0.649**; §7.1 now says which number it quotes and why the difference does not change the conclusion.
- Prevention: before moving a file out, grep for the code that reads it — `template/` was on the move list until `build_docx.py`'s `TEMPLATE = ROOT / "template" / ...` said no.
- Next: none.

### S-031 · 2026-12-06 · SKILL.md re-framed around this project, with nothing removed — [STEP]
- Did: Added §0.3 (the project in one place: claim, the six rates, scale, what failed, the objection answered, where the evidence is, and a load map so a future session need not read 3,000 lines) and §34 (crosswalk of fourteen playbook rules against what the project measured: six held, three the project violated, three failed or needed fixing, two reversed a claim). Renumbered the two sections that followed, updated frontmatter, changelog, state pointer and the one-page card.
- Result: 3,023 → 3,086 lines; 49 lines added, 4 changed (two version strings, two heading numbers). Paragraph-set diff against the pre-edit file shows **no other line removed**.
- Evidence: `python3` set-diff of `/tmp/SKILL.before.md` vs `SKILL.md` → `removed lines: 4, added lines: 49`, and all four removals are the intended edits.
- Effect: The file now answers "what did this project do, and which of its own rules did it follow?" in one page, while every pass log (§12, §20, §26–§29), every failure entry (S-001–S-030) and every measured table are untouched. Three evidence citations in §34 were corrected before commit (units-vs-runs pointed at S-024 instead of §5.1/§16.3; the retraction pointed at S-021 instead of §4.3).
- Next: none.

### S-030 · 2026-12-06 · The evidence file did not add up, and two generators undid a correction — [FIX]
- Did: Re-ran everything from a clean state and compared each artefact against the others: the PDF against `PAPER.md`, `FINAL.md` against the run directories, and the generators against the files they write.
- Result: Three defects. (i) **`FINAL.md`'s per-corpus run counts summed to 2,739 while its own total row said 2,832** — a 93-run gap made of the 68-run pilot (unlisted), plus 13/7/5 records in `runs2`/`runs6`/`runs7` that the analysis subsets had excluded without saying so. The table is now counted from the directories (68 + 1,212 + 504 + 120 + 160 + 288 + 480 = 2,832), carries a `directory` column, and its `units` column no longer double-counts the two corpora that re-read existing units (it summed to 78 against a stated 54). (ii) **`confirm.py` rewrote `CONFIRMATORY.md` with "pre-registered"**, undoing S-023 every time it ran, and **`consolidate.py` rewrote `FINAL_RESULTS.md` without the superseded banner** added in S-027. (iii) The paper's §3.1 said "six corpora" and then enumerated five — the blind-requirements corpus was missing from the list.
- Evidence: `rows sum to 2832 | total row says 2,832` after the fix; `git status` clean after running `consolidate.py`, `confirm.py`, `analyze_c5.py` and `leakage.py` twice; `grep -c pre-registered delta_test/harness/*.py` → 0.
- Effect: Corrections now live in the generators, not only in their output, so no script can reintroduce a claim the project has retracted. §3.1 enumerates six corpora. Body still ends on page 8, 11 pages, abstract 198 words; PDF text is identical across rebuilds (only `/CreationDate` differs).
- Prevention: after any correction to a generated file, edit the generator and run it twice. A document that is regenerated from a script is not corrected until the script is.
- Next: none.

### S-029 · 2026-12-06 · The circularity objection answered with a measurement, and every reference certified — [VICTORY]
- Did: Two things the previous verdict said could not be done. (i) Checked all 9 references and all 10 model identifiers against public sources with web search and page fetches. (ii) Answered "you told the model the test" by measuring it: `delta_test/harness/leakage.py` compares each text arm in `arms/` against the judge's own acceptance/test text for the ten corpus-5 units.
- Result: **Two reference defects and one over-claim.** arXiv:2312.12575 is by **Ullah**, Han, Pujar, Pearce, Coskun and Stringhini, not "Bostanci" — corrected. Kleinberg & Raghavan's article number (e2018340118) added. The "16% of 29 empirical studies" claim could not be located in the SoK's public record and was removed; §1 now quotes the TSE review verbatim ("did not encounter any direct, causal evidence …"), including its caveat that absence of evidence is not evidence of ineffectiveness. PrimeVul's 68.3 → 3.1 is real but is a *transfer* measurement, and §2 now says so. All ten model identifiers resolve: gemma-4-31b-it and gemma-4-26b-a4b-it on Hugging Face, claude-haiku-5-5, gpt-5.6-luna, gemini-4-argon, grok-4.7, qwen3.8-27b, glm-5.3-flash, deepseek-v4.1-flash, llama3.2. On the objection: **0.0% of arm lines appear verbatim in the judge** at all seven text arms; judge-literal coverage is 1.4–9.8% and the highest-coverage arm (`BI`, 9.8%) is the worst performer (51.1%); overlap with the property *statement* orders the arms at Spearman ρ = **−0.89** (n = 7).
- Evidence: `docs/REFERENCE_VERIFICATION.md` (one row per reference and model, with the page that confirms it); `delta_test/results/LEAKAGE.md`; `python3 delta_test/harness/leakage.py`.
- Effect: The body now answers the objection in one paragraph with three numbers rather than an argument, Table 8 carries the audit in Appendix B, and §4.3 points at it. This is the difference between a claim a reviewer must accept and a claim they can check. Body still ends on page 8; total 11 pages; abstract 198 words.
- Prevention: the audit that produced the previous failure (S-028) did not read the citations. A citation is a claim like any other: it needs a source, and the source needs a page.
- Next: nothing to close on this axis; the remaining risks are the ones no edit removes (prose drafted with machine assistance, the pre-specified primary failing).

### S-028 · 2026-12-06 · The paper failed the brief on four points it claimed to pass — [FAILURE]
- Did: Re-read `docs/Guidelines.md` against the PDF instead of against my own checklist, applying the brief's literal wording.
- Result: Four failures the earlier audit missed. (i) **No table was numbered**: the brief says "Number all figures … and tables (Table 1, Table 2…)" and all seven tables were anonymous. (ii) **No exhibit was referenced in the text**: the brief says place them "near where they're first referenced", and nothing referenced any figure or table. (iii) **The instrument-validity number was stale**: Appendix A said "38/38" while the abstract said "48 accepted" — 38 counts only the four hand-built corpora, and the admission list also ran 8/8 before 6/12, against §3.1's own corpus order. (iv) **Four references were uncited**, including one (`Geifman & El-Yaniv`) with no role in the method at all.
- Evidence: `grep -c "Table [0-9]" PAPER.md` → 0 before, 7 after; `grep "Figure [0-9]"` outside captions → 0 before, 3 after; §3.2 admission list versus `FINAL.md`'s 48/54.
- Effect: Seven tables now carry captions as a merged, borderless top row **inside** the table, so no renderer can orphan a caption from its table — which LibreOffice did, twice, when the caption was a separate paragraph. Three figures and seven tables are referenced where they first appear. Validity now reads "48/54 (38/38 on the four hand-built corpora)". Geifman removed; Tran, Van Landuyt ×2, Bakka, Bostanci and Kleinberg now cited in `§2`. The objection the result invites — *is this circular, since the artefact must name the test?* — is answered in §5 rather than left to a judge. Body still ends on page 8, 11 pages total.
- Prevention: an audit is not an audit until it re-reads the brief's wording against the artifact. My earlier `SUBMISSION_CHECK.md` scored row 12 ("figures numbered, captioned, legible") as met while no table was numbered and no exhibit was cited, because the row was written from memory of the template rather than from the template.
- Next: `docs/SUBMISSION_CHECK.md` row 12 and the rubric rows updated; the remaining risks are listed there and cannot be closed by editing (DOI and model-name verifiability offline; the prose was machine-drafted, which the LLM statement discloses).

### S-027 · 2026-12-06 · Repository audited against its own evidence; six inconsistencies removed — [FIX]
- Did: Cross-checked every number and path in the pushed repository against the run records, and read the PDF rather than the source for the figures.
- Result: Six defects. (i) **The paper's arm and implementer counts were wrong**: it said "six language models … 13 arms"; counting identifiers in the 2,832 run JSONs gives **17 arm identifiers and 10 implementer identifiers**, now corrected in `PAPER.md`, `README.md`, `CITATION.cff`, the LLM statement and `FINAL.md`. (ii) `CITATION.cff` still titled the work "pre-registered". (iii) `LICENSE-DATA.md` and `docs/LITERATURE_REVIEW.md` pointed at the pre-reset paths (`prior winners/`, `references_Threat Modelling (Track 2)/`). (iv) `delta_test/mk3_a.py` and `mk3_b.py` hard-coded an absolute path to a CSV that is not in the repository. (v) Five stage reports (`STATUS.md`, `RESULTS.md`, `RESULTS2.md`, `FINAL_RESULTS.md`, `EXTENDED_RESULTS.md`) presented superseded numbers as current — the pilot's 62.9% → 52.4% sits beside the study's 40.0% → 20.0% with nothing to distinguish them. (vi) `FINAL.md` and `CONFIRMATORY.md` said "pre-registered".
- Evidence: a script over `results/runs*/*.json` → `runs 2832`, `distinct arms 17`, `distinct implementers 10`, per-corpus model counts 1/9/2/2/2/2/2. `grep -rn "pre-registered"` after the fix leaves only the literature's own usage (the SoK's 16% figure).
- Effect: Every count in the paper is now reproducible from the stored runs; the five superseded reports carry a banner naming what replaced them and which of their claims did not survive; `delta_test/results/README.md` states that `FINAL.md` governs and explains why 0-byte `.py` files exist. Nothing was deleted — a record with its retractions removed is worth less than one with them.
- Next: none.

### S-026 · 2026-12-06 · Figure 1 overlapped its own text and was 4 pt when printed — [FIX]
- Did: Rendered page 3 of `PAPER.pdf` and looked at it. The overlap was not a layout artefact of the docx or of the PDF build: `delta_test/figures/F1_mechanism.svg` had been hand-placed, with three note lines at y=230–266 running straight through the fifth arm row (y=232–272). The same figure placed at 9.6 cm rendered 11-unit type at about 4 pt, which the brief forbids.
- Result: Rebuilt all three figures from a generator, `delta_test/figures/make_figures.py`. Figure 1 is now a vertical chain on an 11 cm-wide canvas whose geometry is computed from the block list, with type sized in real points (10/8.5 pt); figures 2 and 3 are matplotlib bars generated at their printed width from numbers parsed out of `results/FINAL.md`, so they carry no internal title duplicating the caption. Also fixed: the caption said "four arms" over a five-arm diagram, and Figure 3's caption said "confirmation corpus" where the figure plots corpus 6.
- Evidence: `page 3` render before (text over boxes) and after (clear); `make_figures.py` prints the parsed values — gradient A (40.0, 42.2), RB (43.3, 43.3), B (20.0, 16.7), R (20.0, 17.8); named B 3.9, R 5.4/8.3, RB 18.0/60.0.
- Effect: The figure cannot drift from the table it illustrates, and a sixth arm or a longer note re-flows instead of colliding. Body still ends on page 8; total 11 pages.
- Prevention: render the PDF and read the page before claiming a figure is fine. Both defects were invisible in the source and in the word count.
- Next: none.

### S-024 · 2026-12-06 · Published as `threat-model-knowledge`, one commit, CI green — [VICTORY]
- Did: Created the public repository and pushed `main`, then polled the workflow rather than assuming.
- Result: 4,745 files, one commit `e6c90d8` dated 2026-12-06, visibility `PUBLIC`, default branch `main`, remote ref equal to local HEAD. `DeltaTest instrument check` concluded **success** on that commit — 96 checks, 0 failures on a clean runner.
- Evidence: `gh repo view VasanthSaravanann/threat-model-knowledge --json visibility,url`; `gh run list --json conclusion,headSha` → `success` / `e6c90d8`; `git ls-remote --heads origin`.
- Effect: The submission is reachable at <https://github.com/VasanthSaravanann/threat-model-knowledge>. The repository name now matches the paper rather than the parent directory. One known gap survives: CI runs `verify.py` only, so `consolidate.py`, `confirm.py` and `analyze_c5.py` remain hand-run (S-017's open item, unchanged).
- Next: add the three remaining harness scripts to `.github/workflows/verify.yml`, so "every reported number is recomputed" is enforced rather than asserted.

### S-023 · 2026-12-06 · "Pre-registered" was replaced by "pre-specified" in the paper — [DECISION]
- Did: Replaced every instance in `PAPER.md` and `README.md` (17 and 7 occurrences) before the paper was rebuilt for submission.
- Result: The subtitle, abstract, section headings and Appendix A now say *pre-specified*. `delta_test/PROVENANCE.md` already said the word must not be applied to these arms; the paper was the last document that contradicted it.
- Evidence: `grep -ci "pre-registered" PAPER.md README.md` → 0 and 0; `grep -c "pre-specified\|Pre-specified"` → 17 and 7.
- Effect: The published paper no longer makes a precedence claim it cannot support — the reset in S-022 removed even the weak support that existed. Basis: §33 Q9 and PROVENANCE.md's term table.
- Next: none.

### S-019 · 2026-12-06 · The submission failed four requirements of its own brief — [FAILURE]
- Did: Read `docs/Guidelines.md` against the then-current `PAPER.md` (2,484 words) and `PAPER.pdf` (9 pages, pdfTeX).
- Result: Four required or requested elements were absent or wrong — (i) the report was not in the official template at all; (ii) author names and affiliations were the placeholder "[Author names and affiliations — to be completed]"; (iii) no LLM Usage Statement, which the template asks for and which this project especially needs, since models are the object of study; (iv) no Code and Data section and no contributions list, both named in the template. The 9-page PDF also exceeded the 8-page cap once references and appendices were counted the way the brief counts them.
- Evidence: the placeholder string in `PAPER.md`; `pypdf` page count 9; `docs/Guidelines.md` "Submission Requirements", items 1–5.
- Root cause: the paper was written to be read, not to be submitted. Nothing in the workflow checked the brief's checklist, and the checklist lives in a file the paper build never read.
- Effect: Fixed by S-020. Recorded because a project that passes its own reproduction test can still fail the form the submission takes, and only the brief defines the form.
- Prevention: the submission checklist now lives in `paper/build_docx.py --check` (abstract length) and in S-020's audit table, not in a reviewer's memory.
- Next: none.

### S-018 · 2026-12-06 · Project structure reset and verified by re-running the pipeline — [STEP]
- Did: Moved the gitignored corpora and caches under `_corpus/` (`prior-winners/`, `threat-modelling-refs/`, `references_given.rtf`, `text/`, `img/`), moved five process documents into `docs/`, deleted every `.DS_Store` and `__pycache__`, and repointed the four measurement scripts and every markdown reference.
- Result: Root reduced to eleven entries — `README.md`, `SKILL.md`, `PAPER.md`, `PAPER.docx`, `PAPER.pdf`, `CITATION.cff`, `LICENSE`, `LICENSE-DATA.md`, `DOSSIER_TEMPLATE.md`, `AGENTS.md` and the directories `delta_test/`, `docs/`, `paper/`, `_measure/`, `template/`, `_corpus/`. All four measurement stages ran in the new layout and reproduced the published numbers.
- Evidence: `python3 _measure/extract.py` → "wrote 13 papers to …/_corpus/text"; `measure.py`, `score.py`, `detect.py` each wrote their JSON; `t-test A=0.24 C=0.89 p=0.018` reproduced from `score.json`.
- Effect: Paths are now given in one place per document, the corpus is unambiguously input rather than part of the repo, and a clean clone contains only what a reader needs.
- Next: none.

### S-017 · 2026-12-06 · The public push passed the instrument check — [VICTORY] **(superseded by S-021/S-022)**
- Did: Polled the workflow triggered by S-016's push instead of assuming it was green.
- Result: `DeltaTest instrument check` — status `completed`, conclusion **success**, on `ad73278`. The 96 instrument checks passed on a clean GitHub runner, so the reproduction claim in the root README holds without the gitignored PDFs (they are only needed by step 1 of §31's skill verification, not by `verify.py`).
- Evidence: `gh run list --limit 2 --json name,status,conclusion,headSha` → `success` / `ad73278153498de7b8af38fa8810090fca9296a6`.
- Effect: A stranger cloning the public repository can run `python3 delta_test/harness/verify.py` and get the same 96/0 result CI got. One negative: CI covers `verify.py` only — `consolidate.py`, `confirm.py` and `analyze_c5.py` are not in the workflow, so the README's other three commands are unverified by CI.
- Next: add the three remaining harness scripts to `.github/workflows/verify.yml` if the claim "every reported number is recomputed" is to be CI-enforced rather than merely true when run by hand.

### S-016 · 2026-12-06 · Repository published, history intact — [VICTORY] **(superseded by S-022: that remote was deleted and its history reset)**
- Did: Created the remote `VasanthSaravanann/apart_research` as a **public** repository and pushed `main` with the full history rather than a squashed snapshot.
- Result: Remote `refs/heads/main` = local HEAD `ad73278`; 24 commits, 4,740 tracked files, default branch `main`, visibility `PUBLIC`. `raw.githubusercontent.com/.../main/SKILL.md` returns 237,011 bytes, byte-identical to the local file.
- Evidence: `gh repo view VasanthSaravanann/apart_research --json visibility,url`; `git ls-remote --heads origin`; `wc -c SKILL.md` (237011 local and remote).
- Effect: Closes the open item in S-013 ("Next: … then push"). The development order survives on the remote, so §28's dev log and S-001–S-015 can each be checked against the commit they describe; the two licensing exclusions still hold — `_corpus/prior-winners/` and the supplied `_corpus/threat-modelling-refs/`, `_corpus/text/`, `_img/`, `*.rtf` are gitignored and are **not** on the remote.
- Next: the CI workflow `DeltaTest instrument check` (`.github/workflows/verify.yml`) runs on this push; confirm it is green, since a public repository now advertises the reproduction claim to strangers.

### S-015 · 2026-12-01 · Load-bearing state pulled up; process documents consolidated — [DECISION]
- Did: Audited every supporting document for state-class content (settled decisions, blockers, next actions, failures) that existed nowhere in this file, then consolidated the six process documents into one.
- Result: The project's own gap statement, its four contributions and its surviving claim were only in `docs/RESEARCH_GAP.md` and `PAPER.md`; they are now in §28.0 with pointers. The six process files (`AUTONOMOUS_PLAN`, `BOUNDARY_PLAN`, `REVISED_PLAN`, `HEADROOM`, `ADAPTION_USE`, `PAPER_DRAFT`) became `docs/process/PROJECT_HISTORY.md`.
- Evidence: §28.0; §31's file map; `wc -c` before and after.
- Effect: Settles the question "can every other markdown file be folded into SKILL.md?" — **no, and doing so would break the protocol it is meant to satisfy.** The rule that follows is stated in §28.0: state lives here, depth lives in `docs/`, and a supporting document may never be the only home of a fact needed to understand the project.
- Next: none.

---

## 30. The five playbooks the first four passes were missing

Each of these was listed as an open improvement and is written here from corpus evidence plus the executed project in §28. They close the gaps that had no home.

### 30.1 The artifact rubric (closes: artifact quality was measured least)

9 of 13 winners linked an artifact of their own (corrected in v4.0.0 — see §1.3 footnote 3), and §21 shows the artifact is what carries the vote in the artefact-led track. Yet the first four passes measured prose to the sentence and the artifact by anecdote. Score yours against this before submitting.

| # | Check | Full marks | Evidence it matters |
|---|---|---|---|
| 1 | **A stranger can state your claim after 60 seconds** | They say your one-sentence claim back unprompted | §5.1's minimal-sufficient test |
| 2 | **One command reproduces the headline number** | `make` or a single documented command, from a clean clone, no network | §7.2 fail 8 |
| 3 | **The demo shows the failure, not the success screen** | The video contains the moment the thing does the bad thing | Minecraft and S.C.A.M. both show the failure |
| 4 | **The stack is named** | Wav2Lip, RVC V2, SvelteKit, Vercel — the reader can rebuild it | §6.3 |
| 5 | **The limitation is numeric** | "We indexed ~300 papers, under 5% of the dataset" | §6.3 |
| 6 | **A control run is included** | The same prompt with the safety measure on | §24.3 point 5 |
| 7 | **Cost per use is stated** | "about $0.015 per audit" | §5.9 |
| 8 | **A README that says what is *not* included** | Third-party data excluded, with the reason | this project's own README |

**What the rubric scores on the real corpus** (§33.2 action 1, `_measure/detect.py`; five of the eight checks are automatable):

| Check | Papers passing | Reads as |
|---|---|---|
| A2 one-command repro surface | 9/13 | matches the corrected artifact count exactly |
| A4 stack named | 8/13, but **5/5 tier A vs 1/5 tier B** | the strongest separator in the rubric — name your stack |
| A5 numeric limitation | 6/13 | a real differentiator, and cheap |
| A6 control run included | 8/13 | near-universal; not a differentiator |
| A7 cost per use stated | **2/13** | confirms §12.3 item 5 with a number: almost nobody reports cost |

The caveat: these are word-presence proxies. A4 fires on any mention of a framework name, which a paper citing PyTorch for unrelated reasons would pass. Read the check, do not trust the regex.

**The 2-minute video, shot list.** 0:00 the claim in one sentence, on screen as text · 0:10 the artifact doing the thing · 0:50 the failure or the comparison · 1:20 the number · 1:40 the link. No title card longer than 3 seconds, no music, no voice-over reading the abstract. A judge watching on mute should still follow it.

### 30.2 The compute and cost model (closes: no budget class)

§15.2 audits assets by access, freshness and queryability. It has no money axis, which excludes anyone without credit. Add this before step 2 of §18.1.

| Budget | What is still possible | What is not |
|---|---|---|
| **$0** | Logged-trace analysis, released checkpoints, public datasets, a memo, a definitional reconciliation, a blind-spot map on existing outputs, a demo of a local model | Replay/steering designs that need query access to a frontier policy |
| **< $20** | One honest control + one positive control at n=20 on a cheap model; the MPE's four cells | Multi-model generality; 150-game headlines |
| **< $100** | The exemplar's scale: ~500k calls, 550 games, 5 model families | Nothing relevant — this is the top of the useful range |

**Estimate before you start, in three lines:**

```
calls = conditions × units × rounds × agents
tokens ≈ calls × (prompt + completion) × 1.3   # 30% repair overhead (§28.5)
cost  = tokens × price(model, prompt/completion split)
```

The 1.3 factor is measured, not defensive: 17% of runs needed a repair round and repairs took 55% of tokens at peak. Budget the repair, or gate repair to structural failures only (§28.2 F7).

**Report cost per decision, not total spend.** "$44.10" is a curiosity. "$0.015 per audit" is the number that makes the method deployable, and almost nobody reports it.

### 30.3 The statistics minimum (closes: multiplicity, power, units)

Sprint papers are judged by researchers who will check one thing: whether the number supports the sentence. Six rules cover almost every case.

| Rule | What to do | Why |
|---|---|---|
| **Intervals, always** | Wilson for proportions; bootstrap for anything else; state n beside every rate | A rate without an interval is a point estimate pretending to be a fact |
| **Matched rates for any comparison** | Compare at a fixed false-alarm rate, not at each method's favourite threshold | §2.10's Table A4 |
| **One primary metric, named before** | Everything else is secondary and labelled | Prevents the garden of forking paths |
| **Multiplicity** | If you test k hypotheses, say so and correct (Holm) or declare the family | §28 found a pre-registered effect at p=0.039 that died at Holm 0.487 |
| **Power, honestly** | State what your test could have detected. "The false-alarm test requires zero alarms and has little power" is a strength | §5.7 |
| **Units, not runs** | An ordering claim needs independent units per level (§16.3) | 2,832 runs over 54 units could not test 7 levels |

**The sentence that buys the most trust:** "This test is underpowered for a 5% rate; it is evidence against 10%, not proof of 5%." Naming your own test's weakness costs one sentence and makes every other number credible.

### 30.4 Team sprints (closes: the schedule assumed one person)

§5.10 and §19.3 are solo schedules. With 2–4 people the failure mode changes completely: it is no longer too little time, it is **two people writing the same section in different voices** and **nobody owning the evidence table**.

| People | Split that works | Split that fails |
|---|---|---|
| **2** | One owns the artifact and every number; one owns the paper and the figures. Evidence table is jointly owned and frozen at hour 16 | Both write prose; the artifact is "someone else's job" |
| **3** | Artifact, evaluation, writing. The evaluation owner also owns the deviation table | One person does all three while two "help" |
| **4+** | Add a dedicated adversary: someone whose only job is §7.3's twenty questions and the falsifier | Everyone writes their favourite section |

**Coordination rules that survive a sprint:**

- **One voice owner.** All prose passes through one person before submission. Mixed register is the most visible team defect and the easiest to fix.
- **Freeze the evidence table at hour 16.** After that, cells are filled, not redesigned. Every late redesign costs a day.
- **One person commits the pre-registration** and nobody edits it afterwards; amendments go in the deviation table.
- **Async handoff artefact:** a single `STATUS.md` with the four claim-lattice slots, the MPE cells, and what is blocked. Not a chat log.

### 30.5 The no-artifact fallback (closes: artifact was near-mandatory with no exception path)

9 of 13 linked an artifact, and §21.3 says a working thing plus a link beats a well-written nothing. But a solo entrant with 24 hours and no API budget cannot build one, and the file previously had no path for that case other than "fail".

**If you cannot ship an artifact, ship one of these instead** — all are artefacts, none needs a build:

| Substitute | What it proves | Effort |
|---|---|---|
| **A re-analysis of someone else's released data** with a new statistic, plus the CSV of your numbers | you can do the work | 3–4 h |
| **A worked single case, exhibit-style**, with the raw output and its control (§24.3) | the phenomenon is real | 1–2 h |
| **A specification** you did not implement — an MDP, a threat model, a protocol — labelled as a proposal | you can specify a system (§6.4) | 2–3 h |
| **A decision memo** with a named instrument and a timeline (§6.2) | a real decision could change | 3–4 h |
| **A public notebook** that rebuilds a published number and shows where it does not replicate | you can check claims | 2–3 h |

**What does not substitute:** a plan for an artifact, a mock-up with no behaviour, or a "future work" section describing the demo you would have built. Those read as the absence they are.

### 30.6 The corpus sampling frame (closes: selection was undocumented)

§12.1 recorded the procedure but never the inclusion criteria. Here is what can and cannot be stated:

| Property | Value | Status |
|---|---|---|
| Files | 13 PDFs in `_corpus/prior-winners/` | verified |
| Pages / words | 130 pages, 40,406 words | verified (§12.1) |
| Events represented | ≥5 named partners across 2024–2026 | verified from footers |
| **Selection rule** | "submissions presented to me as winners" | **unknown — not documented at collection time** |
| **Placement** | first / second / honourable mention | **unknown — no event results obtained** |
| **Exclusions** | whether other winners existed and were omitted | **unknown** |

**This is the file's largest unaddressed validity threat, and it cannot be closed by analysis.** Two honest consequences: (1) every statement of the form "winners do X" means "these 13 documents do X"; (2) the twelve invariants in §1.5 are *common properties of a convenience sample*, and §12.4's warning that some may be true of all submissions stands. Anyone re-running this on a fresh corpus should record the selection rule and the placement at collection time, before reading a single paper.

---

## 31. File map

| Path | Role |
|---|---|
| `SKILL.md` | **Canonical.** The skill and the project brain. One copy. |
| `_corpus/text/*.txt`, `_meta.json`, `_metrics.json` | Extracted text and per-paper counts (gitignored) |
| `_corpus/prior-winners/*.pdf` | The corpus, 13 files (gitignored for licensing) |
| `_corpus/` | **gitignored input, not part of the repo.** `threat-modelling-refs/` (15 PDFs) and the supplied `references_given.rtf` — this study's literature, not the playbook's corpus |
| **outside the repo** | The sprint kit: `~/Desktop/prior-winners/` holds the 13-paper corpus, `text/`, `img/`, `sprint-kit/_measure/` (the four-stage pipeline and its JSON), `sprint-kit/DOSSIER_TEMPLATE.md` and `sprint-kit/Guidelines.md`. Nothing load-bearing for *this* project lives there; the split is stated in §34.2's logic — playbook assets out, submission assets in |
| `docs/` | Depth and the audit trail: `SUBMISSION_CHECK.md` (the brief, row by row), `REFERENCE_VERIFICATION.md` (every citation and model checked against a public page), `LITERATURE_REVIEW.md`, `RESEARCH_GAP.md`, `VERIFICATION_LOG.md`, `REFERENCES_PLAN.md`, `Guidelines.md`, `process/PROJECT_HISTORY.md` |
| `PAPER.md`, `PAPER.docx`, `PAPER.pdf` | The executed project of §28 (not part of the skill). `PAPER.docx` is the submission in the official template; `PAPER.pdf` is rendered from the same source |
| `paper/build_docx.py`, `paper/build_pdf.py`, `paper/figures.py` | The build: `PAPER.md` → template docx → PDF; figure crops for page budget |
| `delta_test/figures/make_figures.py` | Regenerates Figures 1–3; parses its numbers from `results/FINAL.md` |
| `delta_test/results/README.md` | Which results file governs, what is evidence, and why 0-byte run files exist |
| `delta_test/harness/leakage.py` | Arm text against the judge; Table 8 and the §5 answer to the circularity objection |
| `AGENTS.md` | Repo mechanics only: build and check commands. No history |
| `delta_test/` | That project's harness, corpora and results — the `DeltaTest` instrument |
| `delta_test/PROVENANCE.md` | What the git record does and does not establish about pre-registration |
| `docs/process/PROJECT_HISTORY.md` | The six process documents, merged verbatim: autonomous plan, headroom check, boundary plan, revised plan, credit use, superseded paper draft |
| `template/` | The supplied submission template |
| `LICENSE`, `LICENSE-DATA.md`, `CITATION.cff` | MIT for code, CC-BY-4.0 for corpora and results |
| `.github/workflows/verify.yml` | Runs `verify.py` on every push and fails if the check was vacuous |

**Verify the skill's numbers**, in order:

```bash
cd ~/Desktop/prior-winners && python3 sprint-kit/_measure/extract.py   # step 1: text/ from the 13 PDFs
python3 sprint-kit/_measure/measure.py   # step 2: tables, figures, voice, raster/vector
python3 sprint-kit/_measure/score.py     # step 3: §29.2 and §29.3 in full
python3 sprint-kit/_measure/detect.py    # step 4: §7.2 and §30.1 as detectors
```

All four run offline and rebuild every number in §29, §30.1 and §7.2. They live with the sprint kit because they audit *this playbook*, not the study: the prerequisite is the 13 PDFs, which sit beside them in `~/Desktop/prior-winners/` and cannot be redistributed. That dependency is stated rather than glossed, because "reproduces from a clean clone" is the exact claim §7.2 fail 8 tests and this repository would fail it.

---

## 32. Changelog

| Version | Date | Change |
|---|---|---|
| 3.0.0 | — | Sections 0–26: corpus teardown, five genres, novelty algebra, gap engine, 48-hour build order, win tracks, exhibit device, effort signalling |
| 3.1.0 | — | §27: out-of-sample test on a threat-modelling corpus; adds G6 (published absence), survey attribution, closest-rival sweep; reconciles the official 3×5 rubric |
| 3.2.0 | — | §28: development log from an executed project; 13 failures with root cause, cost and rule |
| **4.2.0** | **2026-12-06** | **Project-first edition.** Adds §0.3 (this project in one place, with a load map so the file need not be read whole) and §34 (crosswalk: fourteen rules against what the project measured — six held, three the project itself violated, three failed or needed fixing, two reversed a claim). No rule deleted, no log entry rewritten. |
| **4.1.0** | **2026-12-06** | Publication reset: `_corpus/` for gitignored input, `docs/` for depth, `paper/` for the build; the submission is generated from `PAPER.md` into the official template. No rule changed. |
| **4.0.0** | **2026-12-01** | **§29–§32. Validated the skill against its own corpus.** Deleted the 70-point threshold (§7.1, falsified: 1/13 clear it). Demoted the 100-point score to a checklist (ρ=0.53, 8 tier inversions). Corrected the sentence-length claim (§12.3 item 7, p=0.232) and the exemplar's table count (10 → 21). Re-budgeted the body for the real 8-page cap and the mandatory theory-of-change paragraph (§2.2). Migrated the survey-attribution rule into §2.16 and units-vs-runs into §16.3, where they had never landed. Assigned paper 6 a tier. Added §30: artifact rubric, cost model, statistics minimum, team split, no-artifact fallback, sampling frame. Added §31 file map and §32 changelog. **Corrected the artifact count 11 → 9** (§1.3 footnote 3) after finding it repeated unverified in six places. **Demoted §7.2's hard fails to a reading checklist** after testing them as detectors: only the apology grep is string-exact. Added §33: open questions, next actions, kill criteria, risks. **Marked §19.1's score-per-hour table as unmeasured** after failing to reconcile it with the executed project's log. |

**Amendments are recorded at the point of the rule**, not only here: a reader who lands on §7.1 or §12.3 sees the correction inline.

---

## 33. Open questions, next actions, and kill criteria

Everything that could be closed from the material in this repository is closed. What follows is what cannot be, stated so the next session does not re-litigate it.

### 33.1 Open questions, with blockers

| # | Question | Blocks | How to close | Cost |
|---|---|---|---|---|
| Q1 | Which properties are *necessary* rather than merely common? | Every prescriptive rule in §1.5 and §7.2 | Obtain 10–15 non-winning submissions from the same events and re-run the marker scan | 1 day, needs organiser cooperation |
| Q2 | Were these 13 first places, or a mixed set? | The strength of every "winners do X" sentence | Ask the organisers for placements | 1 email |
| Q3 | Do the §7.1 weights match a second and third official rubric? | §27.6's mapping, which rests on n=1 rubric | Collect 2 more sprint rubrics | 2 hours |
| Q4 | Is the tier assignment reproducible by another reader? | §29.2 and §29.3, which validate against it | Second coder + Cohen's κ on the 13 | 3 hours, needs a human |
| Q5 | Does a page-1 mechanism figure help or crowd? | §13.4, currently a flagged inference | Show two variants to 5 readers; ask them to state the claim | 2 hours |
| Q6 | Does G6 (published absence) work in a field with no recent survey? | The generality of §4.1's newest species | Try one such field | 1 day |
| Q7 | Does the artifact rubric in §30.1 predict anything? | **Partly closed** — A4 (stack named) separates 5/5 tier A from 1/5 tier B | Hand-code the three non-automatable checks and re-test | 2 hours |
| Q8 | Can §7.2's hard fails be coded reliably by two readers? | §7.2 is now a reading checklist with no inter-coder check | Two readers, 13 papers, report agreement | 3 hours, needs a human |
| Q9 | Does §19.1's score-per-hour ranking hold? | It has no measurement behind it, and §28's log cannot supply one | Log hours per activity during one real sprint | 1 sprint |

### 33.2 Next actions, ordered

| # | Action | Definition of done | Status |
|---|---|---|---|
| 1 | Score the 13 against §30.1's artifact rubric | A table; if it does not separate the artefact-led from the research-led papers, rewrite the rubric | **done** — §30.1; A4 separates 5/5 vs 1/5, A7 passes 2/13 |
| 2 | Apply §7.2's hard fails to the 13 as binaries | Every automatable check classified, with its over-firing named | **done** — §7.2; 4 of 8 automatable, only fail 6 is string-exact |
| 3 | Q8: hand-code all eight hard fails for the 13 | A pass/fail matrix a second reader could reproduce | open — needs reading, ~3 hours |
| 4 | Q4's second coder | A κ, or an explicit statement that no second coder was available | open — needs a human |
| 5 | Q1's losing set | 10–15 additional PDFs in `prior-winners/losers/` and a re-run of the kit's pipeline | open — needs organiser cooperation |

Actions 1 and 2 are complete: they tested the two parts of §7 that survived §29.2, and both came back qualified rather than clean. Actions 3–5 need a human or an external party and cannot be closed from this repository.

### 33.3 Kill criteria

This project stops, or gets rewritten, if any of the following happens:

- **A losing set shows the twelve invariants are true of all submissions.** Then §1.5 is not a pass/fail list but a description of the genre, and it must be retitled and demoted.
- **The §30.1 artifact rubric fails to separate artefact-led from research-led papers.** Then artifact quality is not a scoring dimension the way §21 claims, and the win-track model (§22) loses its strongest support.
- **A second coder's κ on the tier labels is below 0.4.** Then §29.2 and §29.3 are measuring my reading, not the papers, and both must be marked void rather than corrected.
- **Two more official rubrics contradict §27.6's mapping.** Then the reconciliation is wrong and §7.1's dimensions need re-deriving from the rubric rather than from the corpus.

### 33.4 Risks and unverified claims

| Claim | Status | What would falsify it |
|---|---|---|
| "9 of 13 linked an artifact of their own" | verified twice — by reading and by an automated link scan, which agree | a tenth link found in a footnote |
| "The decisive number is on page 1–2 in the strongest papers" | measured (§23.1), single coder | a second coder placing it differently |
| "Numeral density separates tiers" | measured, p=0.036, uncorrected for 10 comparisons | multiplicity correction, or a losing set |
| "A working thing beats a well-written nothing" | **inference from 2 cases** | any losing submission that was well written and artifact-free |
| "The §7.1 dimensions are the right dimensions" | **inferred, n=1 rubric; and the score is unstable to a one-line code fix** (§29.2) | Q3 |
| "The corpus is representative of Apart sprints" | **assumed, selection undocumented** (§30.6) | Q2, or a year/partner not represented |

---

## 34. Crosswalk — this playbook against this project

Every rule below was written from the corpus, then used, and the outcome is measured. This
is the section that makes the rest of the file checkable: a rule with a "held" row has been
tested by an executed project; a rule with a "failed" row has been tested and did not
transfer; a rule with a "violated" row was tested and the project broke it, which is the
most useful row of all.

| # | Rule (where it lives) | What this project did | Outcome | Evidence |
|---|---|---|---|---|
| 1 | Reproduce from a clean clone with one command (§7.2 fail 8) | `python3 delta_test/harness/verify.py` — no network, no key, no model call; fails rather than reporting a vacuous pass (a cwd bug once made it print "0 checks, 0 failures") | **held**, after a failure | 96 checks, 0 failures, root and `delta_test/` |
| 2 | The claim must be statable in 60 seconds (§30.1 check 1) | One sentence in the abstract, one table (§4.2) that contains the whole result | **held** | `PAPER.pdf` p1, Table 2 |
| 3 | Show the failure, not the success screen (§30.1 check 3) | The headline is a failed primary (Holm 0.487), two retractions and five arms reported inert | **held** | §4.1, §4.3, `FINAL.md` "Reported as failed" |
| 4 | Name the stack so it can be rebuilt (§30.1 check 4) | Ten model identifiers, temperatures, seeds, one gated repair, per-run JSON | **held** | `PAPER.pdf` §3.4; `docs/REFERENCE_VERIFICATION.md` |
| 5 | The limitation must be numeric (§30.1 check 5) | Ten units per level; 48 of 54 admitted; κ 0.85–1.00; 2/48 dangerous direction | **held** | §5.1, Appendix A |
| 6 | Include a control run (§30.1 check 6) | A design-only arm in every corpus, plus length-matched and matched-shape controls | **held** | Table 2, Table 3 |
| 7 | **Power lives in units, not runs** (§16.3, §28.2 rule 4) | 2,832 runs over 54 units. The runs bought precision on a *paired* contrast and cannot buy a trend test | **violated, knowingly** — and reported as a limit rather than hidden | `PAPER.pdf` §5.1; §16.3 |
| 8 | Numerals and exhibit density are what judges count (§13, §24) | 7 numbered tables in the body (8 with the appendix audit) and 3 figures, every one numbered and cited — **after** an audit found none were numbered and none cited | **violated, then fixed** | S-028; `PAPER.pdf` §4 |
| 9 | The 70-point threshold in §7.1 ranks submissions | Falsified by §29 and deleted; the project used the checklist instead, and stated its own score nowhere | **failed** (the rule, not the project) | §7.1, §29.2 |
| 10 | Sentence length separates tiers (§12.3 item 7) | Corrected at p=0.232; the project did not use it | **failed** | §12.3 |
| 11 | Budget the body for the real 8-page cap and put theory of change first (§2.2) | Body ends on page 8 of 11; theory-of-change paragraph sits immediately after the abstract | **held**, enforced by a build gate | `paper/build_pdf.py` audit |
| 12 | Coverage of the field's metric is the proxy (§1.3) | Tested directly: 83% nominal coverage coexists with an 18.0% failure rate on the invariants "covered" | **held, and sharpened** — coverage is not protection | Table 4, Figure 2 |
| 13 | A length-matched control is what distinguishes knowledge from verbosity (§27) | The independent-analyst arm's apparent harm vanished when its output was truncated to B's length | **held, and it reversed a claim** | `PAPER.pdf` Table 3, §4.3; `FINAL.md` |
| 14 | Write the pre-registration before the data or say you did not (§28.2) | No plan file was ever committed before its run, and the publication history was later reset. The paper says **pre-specified**, never pre-registered | **violated, and stated** | Appendix B, `delta_test/PROVENANCE.md`, S-021/S-023 |

### 34.1 Four rules this project added to the playbook

1. **An audit is not an audit until the brief is re-read against the artefact.** Seven tables were unnumbered, ten exhibits were uncited, and a numeric contradiction sat between the abstract and its own appendix — all while a checklist in the repository said the rows were met (S-028).
2. **A correction to a generated file must be made in the generator.** Two scripts reintroduced the word "pre-registered" and stripped a superseded banner on every run, silently undoing fixes made in their output (S-030).
3. **Render the page before calling a figure fine.** Figure 1 had three note lines running through its fifth row, and its type rendered at 4 pt; both were invisible in the source, in the word count and in the figure's own file (S-026).
4. **A citation is a claim.** Nine references and ten model identifiers were checked against publisher pages and model cards; one first author was wrong, one statistic could not be located and was removed (S-029, `docs/REFERENCE_VERIFICATION.md`).

### 34.2 What the crosswalk cannot tell you

Whether these rules make a *judge* score higher. Rows 1–6 and 11–13 describe form that a reviewer can check; rows 7–10 and 14 are the places where this project either broke a rule or found one false. The remaining risk is the one no edit removes: the prose was drafted with machine assistance, which the LLM statement discloses, and the pre-specified primary failed, which the paper reports as failed.

---

## Appendix: one-page card

> This card is the playbook's pre-flight list. Which of these boxes the executed project actually
> ticked — and where it broke one — is §34.

```
BEFORE YOU WRITE
  [ ] brief questions copied by number, with their verbs
  [ ] genre chosen (§6)          [ ] WIN TRACK chosen: N / A / I / L (§22)
  [ ] ASSET SENTENCE written: "I can [verb] [object] on [n] [units] because I have [asset]"
  [ ] BUDGET line written: calls x tokens x 1.3 x price (§30.2)
  [ ] gap species named (§4.1)      [ ] falsifier written
  [ ] 2-sentence novelty algebra    [ ] 4 claim-lattice slots
  [ ] MPE designed: H / P / B / S   [ ] decisive number identified
  [ ] closest-rival sweep done with THEIR vocabulary (§2.16)

WHILE YOU BUILD
  [ ] H honest control (n>=20)      [ ] P positive control (n>=20)
  [ ] 3 baselines (incumbent / best variant / LLM)
  [ ] MATCHED-FPR table             [ ] n stated     [ ] intervals
  [ ] a number for C1 by hour 12    [ ] blind-spot case quantified
  [ ] pre-registration committed ALONE, before the first call (§5.6)
  [ ] cost table (dollars per audit)  [ ] multiplicity named if k>1
  [ ] ordering claim -> trend test on UNITS, not more runs (§16.3)

LAYOUT (§23–24, §29.3)
  decisive number on page 1-2   OR   exhibit on page 2-3   (never both late)
  repeat the decisive number in three registers: claim, argument, evidence
  one visual per claim; visual content on 30-50% of pages
  n<20 -> EXHIBIT (raw output + prompt + control), n>=30 -> TABLE
  the three measured tier signals: figures, early number, numerals/1k

WHILE YOU WRITE
  body 40% / apparatus 60%  -- OR the 8-page budget: 3,000-3,500 words (§2.2)
  intro 17 | related 10 | method 31 | setup 9 | results 27 | disc 4 | concl 2
  theory of change before the intro (required, §2.2)
  every abstract clause -> a table        headings as claims
  captions as findings                    one table, one objection
  median sentence <=18 words (house style, not a scoring lever);
  >=50 numerals per 1,000 (this one IS measured: p=0.036)
  >50% of results sentences carry a number
  one <=6-word sentence per 250 words, at a turn
  figures drawn (vector), mechanism first, no default bar charts
  no apology; no "novel"; no future-work list

BEFORE YOU SUBMIT
  [ ] clean clone reproduces the headline number
  [ ] all references open; surveyed works attributed to the survey
  [ ] 20 judge questions answered (§7.3)
  [ ] 3-minute demo delivered out loud; 2-minute video shot to §30.1
  [ ] the vote-winning sentence exists and is quotable
  [ ] title + abstract + captions read alone still make the argument
  [ ] deviation table exists; prior-work disclosure if applicable
  [ ] §7.1 used as a checklist -- the 70-point threshold is withdrawn
```

---

*Compiled from 13 winning Apart Research submissions. Rerun §12.1 on any new corpus before trusting these numbers.*

*§27 is a fourth-pass log from a second corpus (15 threat-modelling papers, 2022–2026) that tested the procedure out of sample; it amends §4.1 (G6), §2.16 (survey attribution) and the pre-commit checklist (closest-rival sweep). §28 is the first log written from executing a project end to end — 2,832 runs, 13 recorded failures, six rules added. §29 is the fifth pass, which audited this file against its own corpus and deleted a claim that did not survive: the 70-point threshold is withdrawn, the 100-point score is now a checklist, and the sentence-length claim is corrected. Companion files: `docs/LITERATURE_REVIEW.md`, `docs/REFERENCES_PLAN.md`, `docs/VERIFICATION_LOG.md`, `delta_test/`; the playbook's own measurement pipeline is outside the repository in `~/Desktop/prior-winners/sprint-kit/_measure/`.*

*Canonical location: `~/Desktop/threat-model-knowledge/SKILL.md`. The skill registry entry at `~/.agents/skills/apart-sprint-winning/SKILL.md` is a symlink to this file; if it is ever a copy, it is stale.*
