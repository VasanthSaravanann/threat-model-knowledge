> **Provenance: pre-specified, not pre-registered.** This plan was committed in the same
> commit as the runs it governs, so the repository cannot establish that it preceded its
> data. Treat every hypothesis below as *pre-specified*. See `delta_test/PROVENANCE.md`.

# Pre-registration — confirmatory run on held-out units

**Written before any run on `corpus2` was scored.** Timestamp: 2026-11-29 (UTC), file committed with the launch.
**Discovery set:** the original 12 units (`corpus/`), already analysed. Everything there is **exploratory** from this point.
**Confirmatory set:** 12 new units (`corpus2/`), authored *after* the discovery analysis, from a different archetype set (token verification, open redirect, archive extraction, template injection, query construction, cache isolation, webhook replay, log redaction, session fixation, upload validation, rate limiting, duplicate-key deserialisation). Their reference implementations pass all three invariants and their naive controls violate exactly one (12/12 and 12/12, verified before scoring).

## Hypotheses

| ID | Contrast | Direction | Status |
|---|---|---|---|
| **H1** | A − B, per implementer | B (expert threat model) has **fewer** violations than A (design only) | primary |
| H2 | A − R | R (requirements) has fewer violations than A | secondary |
| H3 | B − R | threats and requirements differ | secondary |
| H4 | B − M | the matched model beats a mismatched one | secondary |
| H5 | B − F | removing the invariant-relevant threats changes the outcome | secondary |
| H6 | B − X | adding six false threats changes the outcome | secondary |

## Analysis, fixed now

- **Outcome:** intention-to-treat (a module that does not run counts as 3 violations).
- **Unit of inference:** the module contract (n = 12), not the run. Paired within unit.
- **Interval:** cluster bootstrap, 2,000 resamples over units, percentile 95%.
- **Test:** sign-flip permutation, 5,000 draws, two-sided.
- **Multiplicity:** H1 is Holm-corrected across the **two implementers** (2 tests, family α = 0.05). H2–H6 are reported unadjusted and labelled secondary.
- **Models:** `gemma-4-31b-it` and `claude-haiku-5-5`; 3 seeds each; temperature 0.7–0.8; one repair round on functional failure.
- **No stopping rule that depends on the result.** All 12 units, all 6 arms, all seeds run before any confirmatory number is computed.

## What counts as support

- **H1 supported** if the Holm-adjusted p < 0.05 for both implementers and the point estimate is positive in both.
- **H1 partially supported** if one implementer clears the threshold and the other has the same sign.
- **H1 not supported** otherwise; the paper then reports the discovery estimate as exploratory and says plainly that the confirmatory test did not replicate.

## Deviations

Any deviation is appended below with a timestamp, never edited. Deviations include: dropping a model, changing the outcome definition, adding or removing an arm, and any re-run caused by a harness defect (with the defect described).
