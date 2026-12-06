# Boundary corpus — the conditional test

**8 units, functional-only specs, hazard reachable only by abusing a legitimate feature** (share-link escalation, impersonation attribution, key-scope escalation, export re-identification, webhook replay, preview SSRF, bulk-delete token binding, cross-tenant search). Reference clean 8/8; naive violates exactly one 8/8.

**Prediction, written before the run:** B (threat model) beats R (requirements), because a requirement cannot state an abuse it has not imagined.

**Outcome: the prediction failed. B and R tie exactly.**

| implementer | arm | runs | functional | ITT |
|---|---|---|---|---|
| gemma-4-31b-it | A | 16 | 88% | 47.9% |
| | **B** | 16 | 88% | **33.3%** |
| | **R** | 16 | 88% | **33.3%** |
| | E | 16 | 94% | 39.6% |
| | M | 16 | 81% | 43.8% |
| gemma-4-26b-a4b-it | A | 16 | 88% | 43.8% |
| | **B** | 16 | 75% | **29.2%** |
| | **R** | 16 | 88% | **27.1%** |
| | E | 16 | 88% | 43.8% |
| | M | 16 | 81% | 37.5% |

Paired, unit-level (ITT, cluster bootstrap, sign-flip):

| contrast | gemma-31b | gemma-26b |
|---|---|---|
| A − B | +0.44 [+0.19, +0.69] p 0.068 | +0.44 [−0.06, +0.88] p 0.225 |
| A − R | +0.44 [+0.00, +0.81] p 0.125 | +0.50 [+0.12, +0.88] p 0.120 |
| **B − R** | **0.00 [−0.31, +0.25] p 1.00** | **+0.06 [−0.38, +0.69] p 1.00** |

## The design flaw this exposes — and the claim it leaves standing

**R was derived from B.** In every corpus, the requirement arm was written by translating the threat list into requirement register. So R carries *exactly the same knowledge* as B by construction, and can never be informationally weaker. The boundary test therefore cannot distinguish "a requirement cannot express this abuse" from "these two phrasings carry the same information" — and it returned the latter.

That flaw bounds the claim and clarifies it. What the three corpora and four implementers show consistently is a **framing effect, not an information effect**:

| corpus | A − B | A − R | reading |
|---|---|---|---|
| 1 (discovery, 12 units) | +0.47 / +0.53 | — | B helps in direction |
| 2 (pre-registered, 12 units) | +0.39 / −0.36 | +0.81 / +0.53 | **H1 fails**; R replicates |
| 1+2 pooled (24 units) | +0.43 / +0.08 | **+0.74 / +0.51** | R > B, significantly |
| 3 (Adaption-authored, 6 units) | −0.42 / −2.00 | — | no headroom (spec leakage) |
| 4 (boundary, 8 units) | +0.44 / +0.44 | +0.44 / +0.50 | **B = R exactly** |

**The defensible claim:** holding the security content constant, an *imperative requirement* is at least as effective as a *descriptive threat list*, and on the two larger corpora it is significantly more effective (B−R +0.31, p 0.015). The threat list is not a superior vehicle for the same knowledge; it is a different register for it, and the register matters.

That is a practical finding with a five-word recommendation: **write the requirement down.** It is also a falsifiable one: a future study that varies register while holding content fixed should reproduce it.

## What this rules out

It rules out the "threat models anticipate what requirements cannot" defence **as a framing claim**: with identical content, the threat register buys nothing, including in units built specifically to need anticipation.

It does **not** rule out the stronger defence, because this design never tested it: requirements authored *without* the threat analysis, by someone who has only the spec. That is the one experiment this study does not contain, and it is the next one.
