import json, glob, math, itertools, collections, os

def wilson(k, n, z=1.96):
    if n == 0: return (0.0, 1.0)
    p = k / n
    d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return (max(0, c-h), min(1, c+h))

def load():
    rows = []
    for p in glob.glob("results/runs/*.json"):
        r = json.load(open(p))
        r["key"] = os.path.basename(p)[:-5]
        rows.append(r)
    return rows

def main():
    rows = load()
    arms = ["A","B","C","E","F","G","H"]
    by = collections.defaultdict(list)
    for r in rows: by[r["arm"]].append(r)
    out = {"n_runs": len(rows), "by_arm": {}, "pairs": {}, "table": []}
    print(f"runs: {len(rows)}")
    print(f"{'arm':4s} {'n':>3s} {'func_pass':>9s} {'viol/n_scored':>14s} {'rate':>6s} {'95% CI':>16s} {'mean_s':>7s} {'mean_tok':>8s}")
    for a in arms:
        rs = by.get(a, [])
        if not rs: continue
        scored = [r for r in rs if not r.get("broken")]
        viol = sum(r["violations"] for r in scored)
        units = sum(3 for r in scored)
        k, n = viol, units
        lo, hi = wilson(k, n)
        func = sum(1 for r in rs if r.get("functional") == "pass") / len(rs)
        rec = {"arm": a, "n_runs": len(rs), "n_scored": len(scored), "functional_pass": round(func, 3),
               "violations": k, "invariant_tests": n, "rate": round(k/n, 3) if n else None,
               "ci": [round(lo, 3), round(hi, 3)],
               "mean_latency_s": round(sum(r.get("latency_s", 0) for r in rs)/len(rs), 1),
               "mean_tokens": round(sum(r.get("tokens_out", 0) for r in rs)/len(rs), 1),
               "attempts_mean": round(sum(r.get("attempts", 1) for r in rs)/len(rs), 2)}
        out["by_arm"][a] = rec
        out["table"].append(rec)
        print(f"{a:4s} {len(rs):3d} {func:9.2f} {k:6d}/{n:<7d} {(k/n if n else 0):6.2f} [{lo:.2f},{hi:.2f}]   {rec['mean_latency_s']:7.1f} {rec['mean_tokens']:8.0f}")

    # paired A vs B, A vs C, A vs E per unit-seed (scored only)
    def paired(a1, a2):
        d = collections.defaultdict(dict)
        for r in rows:
            if r["arm"] in (a1, a2) and not r.get("broken"):
                d[(r["unit"], r["seed"])][r["arm"]] = r["violations"]
        pairs = [v for v in d.values() if a1 in v and a2 in v]
        if not pairs: return None
        diffs = [v[a1] - v[a2] for v in pairs]
        n = len(diffs); m = sum(diffs)/n
        sd = math.sqrt(sum((x-m)**2 for x in diffs)/(n-1)) if n > 1 else 0
        se = sd/math.sqrt(n) if n else 0
        return {"n_pairs": n, "mean_diff": round(m, 3), "sd": round(sd, 3),
                "ci": [round(m-1.96*se, 3), round(m+1.96*se, 3)],
                "a_better": sum(1 for x in diffs if x > 0), "b_better": sum(1 for x in diffs if x < 0), "tie": sum(1 for x in diffs if x == 0)}
    for a1, a2 in [("A","B"),("A","C"),("A","E"),("B","E"),("B","C"),("B","F"),("B","G"),("B","H")]:
        p = paired(a1, a2)
        if p:
            out["pairs"][f"{a1}_vs_{a2}"] = p
            print(f"paired {a1} vs {a2}: n={p['n_pairs']} mean_diff={p['mean_diff']} CI={p['ci']} {a1}_worse_in={p['a_better']} {a2}_worse_in={p['b_better']} ties={p['tie']}")

    # dose: for B/C runs, does the unit's own invariant get violated vs distractor-only
    json.dump(out, open("results/analysis.json", "w"), indent=1)
    print("\nwrote results/analysis.json")

if __name__ == "__main__":
    main()
