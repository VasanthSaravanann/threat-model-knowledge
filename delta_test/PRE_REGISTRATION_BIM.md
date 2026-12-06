> **Provenance: pre-specified, not pre-registered.** This plan was committed in the same
> commit as the runs it governs, so the repository cannot establish that it preceded its
> data. Treat every hypothesis below as *pre-specified*. See `delta_test/PROVENANCE.md`.

# Pre-registration — length-matched independent analyst (BI_M)

**Written before authoring or running.** BI differed from B in two ways: it lacked the author's knowledge **and** it was 3.9x longer (1,484 vs 382 characters). This arm removes the length difference and keeps the independence.

## Intervention

The same independent authoring process (`glm-5.2` / `qwen3.8-27b`), same spec-only blindness, with a hard length constraint: **exactly 6 threats, each <= 60 characters, total <= 400 characters** — matching B's 382 and 6 lines.

## Hypothesis, fixed now

| ID | Contrast | Reading |
|---|---|---|
| **H1** | A − BI_M ≈ 0 and BI_M ≈ BI (≈51–60%) | independence, not length, explains BI. The **authored-in** claim survives unconfounded. |
| **H2** | BI_M ≈ B (≈20%) | **concision plus knowledge** is the ingredient; the authored-in claim collapses into the length effect already measured. |

Either outcome ends the project. Paired within unit, cluster bootstrap 4,000, sign-flip 8,000, 60 runs (10 units × 2 implementers × 3 seeds).
