> **Provenance: pre-specified, not pre-registered.** This plan was committed in the same
> commit as the runs it governs, so the repository cannot establish that it preceded its
> data. Treat every hypothesis below as *pre-specified*. See `delta_test/PROVENANCE.md`.

# Pre-registration — confirmatory test of the three claims (corpus 5)

**Written before any run on corpus 5.** Committed with the launch. Corpus 5 is 10 fresh units, authored after all prior analyses, with functional-only specs (arithmetic: 2,000-character limit on the text below, not on the spec).

## Claims under test, as they will be stated in the paper

| ID | Claim | Contrast | Prediction | Status |
|---|---|---|---|---|
| **C1** | generic security requirements are inert | A − R_blind ≈ 0 | null | primary |
| **C2** | specific requirements are the strongest intervention | A − R_spec > 0, and larger than A − B | positive, ordered | primary |
| **C3** | specific requirements beat the threat list head-to-head | R_spec − B < 0 (fewer violations) | negative | primary |

## Design

- 10 units × 4 arms (**A** design-only, **B** STRIDE threat list, **R_spec** the invariant-relevant requirements in imperative form, **R_blind** requirements written from the spec by an author blind to B and to the invariants) × 2 implementers (`gemma-4-31b-it`, `gemma-4-26b-a4b-it`) × 3 seeds = **240 runs**.
- Outcome: intention-to-treat. Paired within unit. Cluster bootstrap 4,000 over 10 units; sign-flip permutation 8,000.
- Multiplicity: three primaries, Holm over three. α = 0.05.
- **Ordering check for C2:** A−R_spec > A−B is evaluated on the point estimates with paired bootstrap CIs; if the ordering fails, C2 is reported as unsupported even if A−R_spec is significant.

## Decision rule

- All three supported → the paper states the three claims as confirmatory.
- C1 and C2 supported, C3 not → the paper states specificity as the mechanism and reports the register comparison as inconclusive.
- Any claim with the opposite sign → reported as a failure to replicate on fresh units, and the pooled estimate is labelled exploratory.

No stopping rule that depends on the result. All 240 cells run before any confirmatory number is computed.
