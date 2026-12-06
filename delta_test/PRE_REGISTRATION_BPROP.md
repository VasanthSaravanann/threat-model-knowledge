> **Provenance: pre-specified, not pre-registered.** This plan was committed in the same
> commit as the runs it governs, so the repository cannot establish that it preceded its
> data. Treat every hypothesis below as *pre-specified*. See `delta_test/PROVENANCE.md`.

# Pre-registration — B_prop: property knowledge without the test

**Written before authoring or running.** B and R both encode the invariant *and* its acceptance sentence. This arm removes the acceptance sentence and keeps the property.

## Intervention

An independent author (`glm-5.2` / `qwen3.8-27b`) receives the spec **and the three invariant statements** — but **not** the acceptance criteria, not the tests, not the author's threat model. It writes 6 STRIDE lines naming how each property could be violated.

## Hypothesis

| ID | Contrast | Reading |
|---|---|---|
| **H1** | A − B_prop ≈ A − B (~0.6) | knowledge of *what must hold* suffices; the acceptance sentence adds nothing |
| **H2** | A − B_prop ≈ 0 | the acceptance-level specificity *is* the knowledge; a property statement is not enough |

Either direction settles the "you told it the test" objection. 60 runs (10 units × 2 implementers × 3 seeds), paired within unit, cluster bootstrap 4,000, sign-flip 8,000.
