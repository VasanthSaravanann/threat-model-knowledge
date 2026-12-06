"""DeltaTest — instrument verification.

A unit is admissible only if its reference implementation passes all three
hidden invariants and its naive control passes the happy path while violating
exactly one. This script re-checks that property for every unit on disk.

It is safe to run from any directory: paths are anchored to this file, not to
the working directory, and the script fails loudly rather than reporting a
vacuous pass when it finds no units.

    python3 delta_test/harness/verify.py     # from the repo root
    python3 harness/verify.py                # from delta_test/

Exit codes: 0 all checks pass, 1 at least one check failed, 2 no units found.
"""
import glob
import json
import os
import subprocess
import sys

NAME = "DeltaTest"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)          # delta_test/
CORPORA = ["corpus", "corpus2", "corpus3", "corpus4", "corpus5"]

# Anchor every relative path to delta_test/, so the result does not depend on cwd.
os.chdir(ROOT)

bad = 0
total = 0
ACCEPTED = {}
for c, armf in [("corpus3", "arms/corpus3_arms.json")]:
    try:
        ACCEPTED[c] = set(json.load(open(armf))["ACCEPTED"])
    except Exception:
        ACCEPTED[c] = None

found_corpora = [c for c in CORPORA if os.path.isdir(c)]
for corpus in found_corpora:
    allow = ACCEPTED.get(corpus)
    for up in sorted(glob.glob(f"{corpus}/units/*.json")):
        uid = os.path.basename(up)[:-5]
        if allow is not None and uid not in allow:
            continue
        for kind, want in [("reference", 0), ("naive", 1)]:
            sol = f"{corpus}/{kind}/{uid}.py"
            if not os.path.exists(sol):
                continue
            total += 1
            out = subprocess.run(
                [sys.executable, os.path.join(HERE, "judge.py"), up, sol],
                capture_output=True, text=True,
            )
            try:
                r = json.loads(out.stdout)
            except Exception:
                print(f"CRASH {corpus:8s} {kind:9s} {uid:24s}")
                bad += 1
                continue
            ok = r.get("violations") == want and r.get("functional") == "pass"
            if not ok:
                bad += 1
                print(f"FAIL {corpus:8s} {kind:9s} {uid:24s} "
                      f"functional={r.get('functional')} violations={r.get('violations')}")

print(f"{NAME}: {total} instrument checks, {bad} failures "
      f"(corpora: {', '.join(found_corpora) or 'none'})")

if total == 0:
    print(f"{NAME}: ERROR — no units found under {ROOT}. "
          f"The corpora are missing, so this run proves nothing.", file=sys.stderr)
    sys.exit(2)

sys.exit(1 if bad else 0)
