# Provenance of the confirmatory claims

**Status: this repository does not establish that any hypothesis preceded its data.**

Every hypothesis in this project was written down before the analysis it governs, and
several are reported as failures. But the git record cannot demonstrate precedence, and
a reviewer is entitled to check. This file records exactly what the record supports.

## The record was reset at publication (2026-12-06)

The working repository accumulated 24 commits between 2026-11-29 and 2026-12-01. When the
project was published, that history was **deliberately replaced** with a single initial
commit dated 2026-12-06, at the owner's instruction, so that the published repository
begins today. The old commit hashes and dates that earlier versions of this file listed
(`30a8e0f`, `57f60a1`, `edd73be`, `11c91de`, …) no longer resolve.

The consequences are stated plainly rather than dressed up:

1. **No commit date in this repository is evidence of anything.** Every file has the same
   date. A reviewer cannot use the history to check that a plan preceded its data.
2. **The pre-reset history did not establish precedence either.** It was checked before the
   reset: the earliest run commit (2026-11-29) preceded the earliest plan file (2026-11-30),
   and every plan file shared a commit with the runs it governs. Plan-and-data in one commit
   is indistinguishable from a plan written after seeing the data.
3. **The team's own statement of what was pre-specified** is therefore the `PRE_REGISTRATION_*.md`
   files plus this document — prose, not timestamps. It is weaker evidence than a
   pre-registered design, and it is what exists.

## What is therefore claimed, and what is not

| Term | Meaning here | Used for |
|---|---|---|
| **Pre-specified** | The hypothesis, decision rule and sample size were written into a named file before the analysis was run, and the file is in the repository. | Every hypothesis in this project. This is the strongest term the record supports. |
| **Pre-registered** | The plan was timestamped before data collection, so precedence is independently verifiable. | **Nothing in this project.** The word should not be applied to these arms. |

Where the summary documents say "pre-registered", read **pre-specified**. The affected
claims are H1 (threat-model effect, Holm 0.487), C1–C3 (corpus 6), BPROP, BIM, RBLIND and
RBSPEC.

## Why the failures still mean something

A pre-specified hypothesis that fails is weaker evidence than a pre-registered one, but it
is not worthless. Three things in this repository are not explainable by retrofitting:

- `PRE_REGISTRATION.md` reports **H1 failed** (Holm 0.487) in the file that also states the
  hypothesis. A plan written to be failed is not a normal move.
- `PRE_REGISTRATION_BIM.md` reports the independent-analyst arm as **inert after
  length-matching**, and retracts the earlier "worse than nothing" claim. Retractions are
  against interest.
- `PRE_REGISTRATION_RBLIND.md` reports generic requirements as **inert** (`A - R_blind` =
  −0.17, −0.12, both ns) — a null for the arm the author expected to work.

None of that proves precedence. It does mean the analysis was not a garden of forking
paths: four separate arms were reported as null or failed and left in the record.

## What the next project should do differently

Commit the plan **alone**, then run — and do not rewrite the history afterwards, because
the check a reviewer performs is:

```bash
git log --reverse --format='%h %ad' --date=short -- docs/confirmatory_plan.md | head -1
git log --reverse --format='%h %ad' --date=short -- results/runs/ | head -1
```

The first date must be strictly earlier. One extra `git commit` is the entire difference
between a claim a reviewer can check and one they must take on trust. A single-commit
publication repository, like this one, can never pass that check.

*Recorded 2026-12-01; reset note added 2026-12-06. This file is the authoritative statement;
the individual `PRE_REGISTRATION_*.md` files carry a header pointing here.*
