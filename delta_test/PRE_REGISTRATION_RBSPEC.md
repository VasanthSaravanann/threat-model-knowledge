> **Provenance: pre-specified, not pre-registered.** This plan was committed in the same
> commit as the runs it governs, so the repository cannot establish that it preceded its
> data. Treat every hypothesis below as *pre-specified*. See `delta_test/PROVENANCE.md`.

# Pre-registration — is specificity the controllable variable? (RB_spec)

**Written before authoring or running.** Two blind arms differ only in the instruction:

- **RB** (already run): "write 4–6 non-functional security requirements".
- **RB_spec** (this run): the same, plus *"each requirement MUST name the exact function, condition and expected behaviour — not a category"*.

Both authors see only the spec: no threats, no invariants, no tests.

## Hypothesis

| ID | Contrast | Prediction |
|---|---|---|
| **H1** | A − RB_spec > 0 | an instruction to name the mechanism is sufficient to recover the effect |
| **H2** | RB_spec − RB < 0 (fewer violations) | specificity is the difference between the two blind arms |
| **H3** | RB_spec − R ≈ 0 | explicit mechanism instruction reaches the level of the invariant-derived arm |

## Design

10 corpus-6 units × 1 arm (RB_spec) × 2 implementers × 3 seeds = **60 runs**, added to the existing 240. Paired within unit; cluster bootstrap 4,000; sign-flip 8,000; Holm over H1–H2.

## What it settles

If H1–H3 hold, the paper's claim becomes a prescription rather than a diagnosis: **specificity is the controllable variable, and it can be obtained from a blind author by asking for the mechanism.** If it fails, the effect requires the threat analysis itself, and the earlier RB null is a fact about blindness rather than about phrasing.
