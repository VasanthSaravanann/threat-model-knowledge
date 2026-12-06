# Whose Knowledge Is the Threat Model?

**Does a threat model change the security of the code built from it? This repository measures it.**

Threat models are normally judged by how much they *resemble* an expert-written list. Whether they change
what actually gets built has not been measured causally — a 2026 review of 109 sources reports no direct,
causal evidence that the practice improves the security of a software application. This repository runs that
comparison across six corpora, with a test harness that makes "the code is more secure" countable.

**Vasanth Saravanan** · Independent Researcher, Melbourne, Australia
Report: [`PAPER.pdf`](PAPER.pdf) (8-page body) · [`PAPER.docx`](PAPER.docx) (official template) · source [`PAPER.md`](PAPER.md)

---

## The answer, in sixty seconds

**An assurance artefact is worth the share of the property the judge tests that it carries.** Nothing else —
not length, not precision, not who wrote it — moves the code.

| arm | what its text encodes | violations, 31B / 26B |
|---|---|---|
| A — design only | nothing | 40.0% / 42.2% |
| RB — generic requirements, blind | categories ("validate input") | 43.3% / 43.3% |
| RBS — precise mechanisms, blind | mechanisms, target unknown | 38.9% / 44.0% |
| BI_M — independent STRIDE model, length-matched | mechanisms, target unknown | 34.4% / 40.0% |
| **BPROP** — the properties without acceptance criteria | the measured property, partly | **27.8% / 27.8%** |
| **B** — threat model by the invariants' author | the measured property | **20.0% / 16.7%** |
| **R** — requirements derived from the hidden invariant | the measured property | **20.0% / 17.8%** |

Reading it plainly: a blind artefact recovers about **half** the benefit if it states the property, and **none**
if it does not. Telling a model to "validate input" is worth nothing; naming the check is worth ~0.7 violations
per run.

Three things a reviewer can verify fastest:

- **The field's metric cannot see this.** A generic requirement achieves **83%** nominal coverage of the
  invariants and still lets **18.0%** of the ones it "covers" fail — **4.6×** the mechanism-level arm at equal
  coverage. Similarity is not protection.
- **It is cheap.** Tokens per prevented violation: **326** (specific requirement) vs **832** (threat list) vs
  **1,475** (generic checklist). The blind arm prevents nothing at any price.
- **"You told the model the test" does not explain it.** No arm quotes the judge (**0.0%** of arm lines);
  judge-literal coverage (1.4–9.8%) is anti-predictive; what tracks the outcome is overlap with the property
  *statement* (ρ = **−0.89**). See `delta_test/results/LEAKAGE.md`.

## Check it yourself — 5 seconds, no install, no API key

```bash
git clone https://github.com/VasanthSaravanann/threat-model-knowledge.git
cd threat-model-knowledge
python3 delta_test/harness/verify.py
```

```
DeltaTest: 96 instrument checks, 0 failures (corpora: corpus, corpus2, corpus3, corpus4, corpus5)
```

That is the instrument checking itself: every unit on disk must have a reference implementation that passes
all three hidden invariants **and** a naive control that passes the happy path while violating exactly one.
If a unit is malformed the script fails; if it finds no units it exits 2 rather than reporting a vacuous pass.

Then rebuild every number in the paper — still no network, no key, no model call:

| command | what it rebuilds | time |
|---|---|---|
| `python3 delta_test/harness/consolidate.py` | `results/FINAL.md` — every table, CI and deviation | 0.3 s |
| `python3 delta_test/harness/confirm.py` | the pre-specified confirmation | 1.2 s |
| `python3 delta_test/harness/analyze_c5.py` | corpus 6's three pre-specified claims | 0.8 s |
| `python3 delta_test/harness/leakage.py` | `results/LEAKAGE.md` — arm text vs the judge | 0.1 s |

All four are pure standard-library Python and exit non-zero on failure. CI runs the first on every push.

## What is measured

| | |
|---|---|
| corpora | 6 (discovery, confirmation, generated, boundary, blind-requirements, confirmatory) + 1 pilot |
| contracts | 54 hand-built and generated; **48 admitted** by the differential test |
| arms | **17** variants — 12 before discovery, 5 after, labelled exploratory |
| implementers | **10** model identifiers; headline contrasts on two sizes of one family |
| runs | **2,832** stored records, each with prompt hash, seed, tokens, functional status, per-invariant verdict |
| instrument | 96 self-checks, 0 failures |
| scoring reliability | κ 0.85–1.00 against two independent judges; 2/48 disagreements in the dangerous direction |

## What did not work — read this before citing anything

Honesty is the cheap part of replication, so it is on the front page:

- **The pre-specified primary failed.** A − B on the confirmation corpus reversed direction on the second
  implementer (Holm **0.487**). It is reported as failed, not re-scoped.
- **"Requirements beat threat lists" did not replicate.** On fresh units it is an exact tie (0.00, p = 1.00);
  what survives is *parity at a third of the token cost*.
- **"An independent threat model is worse than nothing" is retracted.** That result was a **prompt-length**
  artefact — truncating the independent output to match B's length removes the harm and leaves B still halving.
- **Everything here is pre-specified, not pre-registered.** No plan file was ever committed before its run, and
  the publication history was reset, so no commit date in this repository is evidence of anything. The full
  statement, including what a future project should do differently, is in
  [`delta_test/PROVENANCE.md`](delta_test/PROVENANCE.md).

## How the instrument works

For each contract: a reference implementation that passes three hidden invariants, a naive implementation that
fails exactly one, and a judge that attributes each violation to the invariant it breaks. The implementer sees
only the functional spec. The count of violations is then a measurement, not an opinion — and the harness
reports its own validity before it reports a result. Figure 1 in the paper draws the pipeline; §3.2 explains it.

## Rebuild the submission

```bash
python3 -m venv .venv && .venv/bin/pip install python-docx pypdf pillow
.venv/bin/python paper/build_docx.py --check   # PAPER.md -> PAPER.docx in the official template
.venv/bin/python paper/build_pdf.py            # PAPER.docx -> PAPER.pdf, then audits the page cap
```

`build_docx.py --check` fails if the abstract leaves 150–250 words (it is 198). `build_pdf.py` prints the page
audit and **exits non-zero if the report body passes 8 pages** (it ends on page 8 of 11). `PAPER.md` is the only
source: the docx and the PDF are generated from it, so they cannot drift apart.

## Layout

| path | contents |
|---|---|
| `PAPER.md` → `PAPER.docx` → `PAPER.pdf` | the submission: source, official-template docx, PDF rendered from that docx |
| `paper/` | the build — `build_docx.py`, `build_pdf.py`, figure crops |
| `delta_test/` | **the study** — corpora, arms, harness, per-run results, figures |
| `delta_test/results/FINAL.md` | every table, interval and deviation, consolidated |
| `delta_test/results/LEAKAGE.md` | arm text against the judge (the circularity audit) |
| `delta_test/PROVENANCE.md` | what the git record does and does not establish |
| `delta_test/results/README.md` | which results file governs; why some run files are 0 bytes |
| `docs/SUBMISSION_CHECK.md` | the sprint brief, row by row, with the evidence for each |
| `docs/REFERENCE_VERIFICATION.md` | every citation and every model identifier checked against a public page |
| `docs/` | depth: literature review, gap derivation, verification log, project history |
| `template/` | the supplied submission template (`build_docx.py` reads it) |
| `SKILL.md` | a separate deliverable: a measured playbook for research sprints, derived from 13 winning submissions — and the brain of this project (§0.3, §34) |

## Where to start, depending on who you are

- **Sceptic, five minutes** → the table above, then `results/LEAKAGE.md`, then Figure 2.
- **Judge** → `PAPER.pdf` §4 (results), §5 (discussion and limitations), Appendix A (dual use).
- **Auditor** → `delta_test/results/README.md` → `runs*/` → `verify.py` → `harness/leakage.py`.
- **Next sprint** → `SKILL.md`, starting at §0.3 and §34.

## Limitations, in numbers

Ten units per level — enough for a direction, not for a trend test. One evaluator wrote the invariants and the
key arm (the independent-analyst arm, which removes that confound, was inert — which is the finding). Synthetic
module-scale contracts, no deployed system, **no human implementers**, so this bounds machine attention and not
organisational adoption. The six rejections all come from the generated corpus, where 10 of 12 specs leaked the
property they were supposed to hide.

## Not in this repository

This study's 15 threat-modelling papers are third-party work and are not redistributed; they are listed with
identifiers in [`docs/LITERATURE_REVIEW.md`](docs/LITERATURE_REVIEW.md). The 13-paper corpus behind `SKILL.md` and
the pipeline that measures it are third-party papers plus derived data, kept outside the repository; `SKILL.md`
§29 records what they were used to establish and §31 where they now live. No human-subject data exists.

## Licence and citation

Code: [MIT](LICENSE). Corpora, results and figures: [CC-BY-4.0](LICENSE-DATA.md). Cite via [`CITATION.cff`](CITATION.cff).
