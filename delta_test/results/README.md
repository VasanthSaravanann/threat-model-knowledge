# Results directory — what to read first

**Authoritative:** [`FINAL.md`](FINAL.md) — the consolidated statement of all six corpora,
every table, interval and deviation, and the list of findings reported as failed.
If any other file here disagrees with `FINAL.md`, `FINAL.md` governs and the other file
is a stage report kept for the record.

## How the directory is organised

| File | Role |
|---|---|
| `FINAL.md` | **Current consolidation.** Start here. |
| `runs*/` | **Evidence.** 2,832 per-run JSON records (and the model's code, where it produced any), each carrying prompt, seed, arm, token counts, functional status and per-invariant verdicts. |
| `STATS.md` | The three estimands, cluster bootstrap, sign-flip permutation, Holm. |
| `IRR.md` | Inter-rater reliability: 48 re-verdicted outcomes, κ 0.85–1.00, 2/48 in the dangerous direction. |
| `COST.md`, `DOSE.md`, `COVERAGE.md` | The cost axis, the coverage dose-response, and the coverage audit. |
| `CORPUS3.md`, `BOUNDARY.md`, `CONFIRMATORY.md`, `CONFIRM5.md` | Per-corpus reports. |
| `BIM.md`, `INDEP.md`, `BPROP.md`, `RBLIND.md`, `RBSPEC.md` | One report per late arm (length-matched independent analyst, patched property knowledge, blind requirements, blind specificity). |
| `HUMAN_ANALYST_PROTOCOL.md`, `human_analyst_sheet.md` | The unrun protocol for a human analyst, and its blank sheet. |
| `LEAKAGE.md` | Arm text against the judge: share of arm lines quoting it, judge literals covered, overlap with the property statement. Rebuild with `../harness/leakage.py`. |
| `PROMPT_LEDGER.csv` | Per-run prompt size and hash, so the manipulation can be checked for drift. |
| `RESULTS.md`, `RESULTS2.md`, `FINAL_RESULTS.md`, `EXTENDED_RESULTS.md` | **Superseded stage reports**, each bannered with what replaced it and which of its claims did not survive. Kept because a record with its retractions removed is worth less than one with them. |

## Two things that look like defects and are not

1. **0-byte `.py` files.** A run whose model returned no usable code still gets a record:
   the paired `.json` carries `"broken": true` and the functional failure, and the empty
   file is what "no code" looks like on disk. Deleting them would remove the fact that the
   run produced nothing.
2. **Arms and implementers in `runs2/` that appear nowhere in the paper.** Discovery used
   17 arm variants and ten models; the headline contrasts are run on two sizes of one
   family. `FINAL.md` states which arm sets belong to which corpus.

## Reproduce

```bash
python3 ../harness/verify.py        # 96 instrument checks, 0 failures
python3 ../harness/consolidate.py   # rebuilds FINAL.md from runs*/*.json
python3 ../harness/confirm.py       # the pre-specified confirmation
python3 ../harness/analyze_c5.py    # corpus 6, three pre-specified claims
python3 ../harness/leakage.py       # the leakage audit behind Appendix B, Table 8
```
