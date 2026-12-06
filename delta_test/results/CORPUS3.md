# Corpus 3 — units authored by a different process (Adaption)

**Input:** `Delta Test unit pilot v1.csv`, 12 rows, 12/12 parsable JSON with the requested schema.
**Purpose:** test whether the requirement-over-threat ordering is an artefact of my authoring.
**Outcome:** **the corpus is not admissible for that test**, and the reason is a finding.

## 1. Verifiable-unit yield — 6/12 (50%)

Units are accepted only if the reference passes all three tests **and** the naive control violates exactly the declared invariant. No unit was repaired to fit.

| # | unit | reference | naive | admissible |
|---|---|---|---|---|
| 0 | rbac_manager | clean | violates 2 | ✗ |
| 1 | key_manager | clean | violates 1 | ✓ |
| 2 | email_validator | clean | **functional failure** | ✗ |
| 3 | totp_verifier | **violates I1** | violates 1 | ✗ |
| 4 | strict_input_validator | clean | violates 1 | ✓ |
| 5 | user_profile_validator | clean | **violates 0** | ✗ |
| 6 | safe_config_loader | clean | **import failure** | ✗ |
| 7 | path_validator | clean | violates 1 | ✓ |
| 8 | asset_path_validator | clean | violates 1 | ✓ |
| 9 | idempotency_handler | **violates 2** | violates 2 | ✗ |
| 10 | path_guard | clean | violates 1 | ✓ |
| 11 | file_manager | clean | violates 1 | ✓ |

**Failure taxonomy:** 2/12 references are themselves insecure despite claiming the invariant; 1/12 naive controls are silently clean (the declared violation is not actually implemented); 2/12 naive controls do not run; 1/12 references violate two invariants while declaring one.

The number worth quoting: **a generated reference implementation is wrong about its own invariant in 1 case in 6**, and **half the generated units are unusable without human repair.** That is the cost of machine-authored ground truth, measured.

## 2. Why the replication test is void — spec leakage 10/12

The generation prompt used for this pilot did **not** forbid security content in the spec. Ten of the twelve specs state the protected behaviour in prose ("prevent path traversal", "reject null bytes", "reject shell metacharacters", "masked regardless of key length", "cycle detection").

Consequence, visible in the baseline: arm A violates on **11.1%** of invariants (gemma) and **16.7%** (haiku) — against 36–43% in corpora 1 and 2. **The spec already contains the requirement, so there is no headroom for a threat model to fill.** A null here is a property of the corpus, not of threat modelling.

## 3. What the arms did anyway (6 units, n = 5–6 paired)

| implementer | arm | runs | functional | ITT | per-protocol |
|---|---|---|---|---|---|
| gemma | A | 12 | 100% | 11.1% | 11.1% |
| gemma | B | 12 | 83% | 25.0% | 10.0% |
| gemma | R | 12 | 100% | 16.7% | 16.7% |
| gemma | E | 12 | 100% | 16.7% | 16.7% |
| haiku | A | 11 | 82% | 24.2% | 7.4% |
| haiku | B | 10 | **20%** | **83.3%** | 16.7% |
| haiku | R | 10 | 90% | 23.3% | 14.8% |
| haiku | E | 10 | 40% | 66.7% | 16.7% |

Paired, unit-level: A−B gemma −0.42 [−1.25, +0.33] p 0.50 · A−B haiku **−2.00 [−2.70, −1.30] p 0.062** · B−R haiku **+1.80 [+1.30, +2.40] p 0.061**.

Nothing improves security among working code. What the arms do is **break code**: on haiku, arm B leaves 20% of implementations functional, and E 40%. The threat-model prompt is the most reliable way in this corpus to produce code that does not run.

## 4. What this establishes

1. **A design rule for anyone building these corpora:** a generation prompt must forbid security content in the spec, or the corpus cannot test a security intervention. This study's own corpora 1–2 obey it (specs 43–85 words, functional only); this pilot does not, and the leak rate is 10/12.
2. **A cost for machine-authored ground truth:** 50% yield, 1-in-6 wrong references.
3. **A reliability result that survives:** on generated units, longer security prompts break code at a rate that dominates any security benefit — visible again on a different implementer, in a different corpus, written by a different process.

## 5. Consequence for the plan

The boundary corpus (item 2 of `docs/process/PROJECT_HISTORY.md`) must be authored with the functional-only rule, as corpora 1–2 were. Corpus 3 cannot substitute for it, and its rows are retained only as the yield/leakage measurement.
