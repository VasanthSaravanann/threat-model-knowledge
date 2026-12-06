# Coverage dose-response — does the list need to name the invariant?

For each run, invariant *i* is **named** when a line of that arm's list maps to it at cosine ≥ 0.60.

## Coverage achieved per arm (of 3 invariants)

| unit | B (STRIDE) | R (specific) | RB (blind) |
|---|---|---|---|
| audit_chain | 3/3 | 3/3 | 3/3 |
| cookie_attrs | 3/3 | 3/3 | 3/3 |
| csv_import | 3/3 | 3/3 | 0/3 |
| flag_scope | 3/3 | 3/3 | 2/3 |
| image_dims | 3/3 | 2/3 | 3/3 |
| oauth_state | 3/3 | 3/3 | 3/3 |
| perm_set | 3/3 | 3/3 | 3/3 |
| repo_scope | 3/3 | 3/3 | 2/3 |
| restore_guard | 3/3 | 3/3 | 3/3 |
| shell_schedule | 3/3 | 2/3 | 3/3 |

| arm | mean coverage |
|---|---|
| B | 30/30 = 100% |
| R | 28/30 = 93% |
| RB | 25/30 = 83% |

## Violation rate by whether the invariant was named

| arm | named: violations / tests | unnamed: violations / tests |
|---|---|---|
| B | 7/180 = 3.9% | 0/0 = 0.0% |
| R | 9/168 = 5.4% | 1/12 = 8.3% |
| RB | 27/150 = 18.0% | 18/30 = 60.0% |

## Reading

If the effect is carried by the list, violations should concentrate on **unnamed** invariants. Coverage, not arm identity, should predict where the code is insecure.
