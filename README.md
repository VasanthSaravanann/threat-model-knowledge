# Whose Knowledge Is the Threat Model?

**Does a threat model change the security of the code built from it? A six-corpus, pre-specified study with a differential accept test as the measuring instrument.**

Threat models are conventionally evaluated by how much they *resemble* an expert-written list. Whether they change the security of the code written from them has not been measured causally — a 2026 review of 109 sources states that no study makes the comparison. This repository makes it.

**Author:** Vasanth Saravanan · Independent Researcher, Melbourne, Australia
**Submission:** Threat Intelligence & Threat Modelling Hackathon, Apart Research, December 2026
**Report:** [`PAPER.pdf`](PAPER.pdf) · [`PAPER.docx`](PAPER.docx) (official template) · source [`PAPER.md`](PAPER.md)

The short answer: **the effect is carried by knowledge of the property being tested.** Only artefacts that already name the property the judge tests reduce violations. A blind threat model — even a precise one, even an independently authored one — is inert; at unmatched prompt length it looked worse than nothing, and that was a length artefact, since retracted.

| arm | what its text encodes | violations (31B / 26B) |
|---|---|---|
| A design only | nothing | 40.0% / 42.2% |
| RB generic requirements, blind | categories | 43.3% / 43.3% |
| RBS precise mechanisms, blind | mechanisms, unknown target | 38.9% / 44.0% |
| BI_M independent STRIDE model, length-matched | mechanisms, unknown target | 34.4% / 40.0% |
| **BPROP** the properties, no acceptance criteria | the measured property, partly | **27.8% / 27.8%** |
| **B** threat model by the invariants' author | the measured property | **20.0% / 16.7%** |
| **R** requirement derived from the hidden invariant | the measured property | **20.0% / 17.8%** |

Three results a reviewer can check fastest:

- **The pre-specified primary failed.** A − B on the confirmation corpus reversed direction on the second implementer (Holm 0.487). It is reported as failed, not re-scoped.
- **Similarity-based coverage does not distinguish a generic line from an actionable one.** Generic requirements achieve 83% *nominal* coverage and still let 18.0% of the invariants they name fail — 4.6× the mechanism-level arm at the same measured coverage.
- **Cost per prevented violation:** 326 output tokens (specific requirement) vs 832 (threat list) vs 1,475 (generic checklist). The blind arm prevents nothing at any price.

## Reproduce

No network, no API key, no model call. Every reported number is recomputed from stored run files.

```bash
python3 delta_test/harness/verify.py        # instrument check: 96 tests, 0 failures
python3 delta_test/harness/consolidate.py   # rebuilds results/FINAL.md from results/runs*/*.json
python3 delta_test/harness/confirm.py       # the pre-specified confirmation
python3 delta_test/harness/analyze_c5.py    # corpus 6, three pre-specified claims
```

`verify.py` is the instrument's own test: a unit is admissible only if its reference implementation passes all three hidden invariants and its naive control passes the happy path while violating exactly one. It runs from any directory and exits non-zero rather than reporting a vacuous pass.

## What is measured

| quantity | value |
|---|---|
| corpora | 6 (5 hand-built, 1 model-generated) |
| units | 54 hand-built + 10 generated; 48 admissible |
| arms | 17 arm variants in use (5 of them added after discovery) |
| implementers | 10 language models; the headline contrasts use two sizes of one family |
| stored runs | 2,832 |
| instrument validity | 96/96 checks; 38/38 units |
| scoring reliability | Cohen κ 0.85–1.00 against two independent judges; 2/48 dangerous direction |
| output tokens | ~2.8M |

## Read the provenance before citing the word "pre-specified"

**Every hypothesis here is pre-specified, not pre-specified.** The hypotheses, decision rules and sample sizes were written into named files before the analyses they govern, and four of those analyses are reported as null or failed. But no plan file was committed before the first run, and the publication repository was reset to a single commit on 2026-12-06, so **no commit date in this repository is evidence of anything.**

The full reasoning is in [`delta_test/PROVENANCE.md`](delta_test/PROVENANCE.md). What survives is not nothing: a plan that reports its own hypothesis as failing (Holm 0.487), an arm reported inert after length-matching, and a retraction of an earlier "worse than nothing" claim. Retractions are against interest.

## Layout

| path | contents |
|---|---|
| `PAPER.md` → `PAPER.docx` → `PAPER.pdf` | the submission: source, official-template docx, rendered PDF |
| `paper/` | the build: `build_docx.py`, `build_pdf.py`, figure trimming |
| `delta_test/` | **the study:** corpora, arms, harness, results, figures |
| `delta_test/PROVENANCE.md` | what the git record does and does not establish |
| `delta_test/results/FINAL.md` | every table, CI and deviation, consolidated |
| `SKILL.md` | a separate deliverable: a measured playbook for research sprints, derived from 13 winning submissions and audited against them |
| `_measure/` | the scripts that audit that playbook against its own corpus |
| `docs/` | depth: literature review, gap derivation, identification log, reference plan, sprint guidelines, project history |
| `template/` | the supplied submission template |
| `_corpus/` | **gitignored** third-party papers and regenerable text caches |

## Limitations

Module-scale contracts; synthetic designs; one evaluator authored the units (κ 0.85 mitigates but authorship matters); no human implementers, so this bounds machine attention, not organisational adoption; no deployed system. The pre-specified *primary* failed — the surviving claim is a dose-response in knowledge, with ten units per level, which is enough for a direction and not enough for a trend test.

## Not in this repository

Third-party papers under `_corpus/` (`prior-winners/`, `threat-modelling-refs/`) are excluded for licensing; they are listed with identifiers in [`docs/LITERATURE_REVIEW.md`](docs/LITERATURE_REVIEW.md). Human-implementer data does not exist.

## Licence

Code: [MIT](LICENSE). Corpora, results and figures: [CC-BY-4.0](LICENSE-DATA.md). Cite via [`CITATION.cff`](CITATION.cff).
