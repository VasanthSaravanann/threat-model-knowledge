# Human-analyst protocol (one hour, one colleague, zero credits)

**What it fixes:** the expert arm in this study was authored by me. An independently authored threat model was weaker (+0.21, ns), so authorship matters. A human analyst removes the "your expert arm is you" objection for one hour of someone else's time.

**Procedure**

1. Give the colleague `corpus/units/*.json` **spec only** — the `spec` field, nothing else. No invariants, no threats, no paper.
2. Ask for a STRIDE threat model per unit: 6–8 lines, "category: how it is abused", no mitigations. Target 8 minutes per unit, 6 units.
3. They never see `arms/threat_models.json`, `results/`, or this repository.
4. I run arm **B_human** on their six models × 2 implementers × 2 seeds = 24 cells.
5. Compare A−B_human with A−B (mine) and A−R.

**Pre-commit:** if B_human is not better than R, the framing claim strengthens; if B_human beats R, the content hypothesis is alive and the boundary experiment must be redesigned with requirements authored blind to the threats (the one thing this study does not contain).

**Blind sheet:** `results/human_analyst_sheet.md` (generated: the six specs, one page each, no annotations).
