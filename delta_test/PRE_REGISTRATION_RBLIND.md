> **Provenance: pre-specified, not pre-registered.** This plan was committed in the same
> commit as the runs it governs, so the repository cannot establish that it preceded its
> data. Treat every hypothesis below as *pre-specified*. See `delta_test/PROVENANCE.md`.

# Pre-registration — the information test (R_blind)

**Written before any R_blind run.** Timestamp 2026-11-30 (UTC); committed with the launch.

## The question the study could not answer

Every existing R arm was written by translating the threat model into requirement register. It therefore carries B's content by construction, and the B−R comparison can only measure **register**. This run measures **information**: requirements written from the specification alone, by an author who never sees a threat model.

## Intervention

For each of the 24 units in corpora 1 and 2, an authoring process receives **only** the `spec` field and the instruction:

> Write 4–6 non-functional security requirements, one per line, each beginning with "The system shall" or "The module shall". Do not write threats, attack scenarios, abuse cases, or STRIDE categories.

Authoring model: `gemma-4-26b-a4b-it` (not the primary implementer). Blind: no invariants, no tests, no threat models, no repository access.

## Hypotheses (fixed now)

| ID | Contrast | Prediction | Status |
|---|---|---|---|
| **H1** | B − R_blind > 0 | threat modelling carries information that requirement-writing does not | primary |
| H2 | R − R_blind > 0 | the filled-in requirement (derived from B) beats the blind one, sizing the information gap | secondary |
| H3 | A − R_blind > 0 | blind requirements still help | secondary |

## Analysis, fixed now

- Implementer `gemma-4-31b-it` (all arms A/B/R/E already collected on the same 24 units); 2 seeds; ITT outcome.
- Paired within unit; cluster bootstrap 4,000 over 24 units; sign-flip permutation 8,000.
- Multiplicity: H1 is a single pre-registered test (α = 0.05, two-sided). H2–H3 unadjusted, secondary.
- **Decision rule, binding:**
  - H1 supported → the paper claims threat modelling adds information requirements cannot supply, with the effect size.
  - H1 null and H2 > 0 → the paper claims the *gap* is exactly what B contributes, and blind requirements recover (1 − H2/R) of it.
  - H1 null and H2 ≈ 0 → the paper claims requirements are sufficient, i.e. the field's practice is a re-registration of knowledge it already had.
- No stopping rule depending on the result. All 24 units, both seeds.

## Deviations

Appended below with timestamps, never edited.
