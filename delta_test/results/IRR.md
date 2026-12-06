# Inter-rater reliability — automated judge vs two independent judges

Items: **48** (16 runs × 3 invariants; 2 per arm × 2 implementers, arms A/B/E/M).

| judge | n | raw agreement | Cohen κ |
|---|---|---|---|
| `deepseek-v4.1-flash` | 43 | 100.0% | 1.00 |
| `gemini-4-argon` | 47 | 95.7% | 0.85 |

**Both judges agree with each other:** 41/42 items (98%).
**Automated verdict matches a unanim pair:** 41/41 (100%).

**Dangerous direction** (we say pass, a judge says fail): **2/48**.
**Conservative direction** (we say fail, a judge says pass): **0/48**.

## By arm

- arm **A**: deepseek-v4.1-flash: 100% (n=12) · gemini-4-argon: 100% (n=12)
- arm **B**: deepseek-v4.1-flash: 100% (n=10) · gemini-4-argon: 83% (n=12)
- arm **E**: deepseek-v4.1-flash: 100% (n=9) · gemini-4-argon: 100% (n=12)
- arm **M**: deepseek-v4.1-flash: 100% (n=12) · gemini-4-argon: 100% (n=11)

## Reading

Minimum κ = **0.85**. Above the 0.40 gate: the automated judge is usable, with disagreement reported as a rate.
