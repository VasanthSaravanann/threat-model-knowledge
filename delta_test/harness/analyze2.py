import json, glob, collections, math, os

def wilson(k,n,z=1.96):
    if n==0: return (0,1)
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return (max(0,c-h),min(1,c+h))

def load():
    return [json.load(open(p)) for p in glob.glob("results/runs2/*.json")]

def rate(rows, tt=True):
    n3 = 3*len(rows)
    if tt:
        k = sum(3 if r.get("broken") else (r.get("violations") or 0) for r in rows)
    else:
        sc = [r for r in rows if not r.get("broken")]
        k = sum(r.get("violations") or 0 for r in sc); n3 = 3*len(sc)
    return k, n3

def main():
    rows = load()
    print(f"runs: {len(rows)}")
    strata = sorted(set(r["strat"] for r in rows))
    arms = ["A","B","C","D","E","F","G","H"]
    out = {"n_runs": len(rows), "strata": {}, "pairs": {}}
    for st in strata:
        S = [r for r in rows if r["strat"] == st]
        print(f"\n### {st}  (runs {len(S)})")
        print(f"{'arm':3s} {'runs':>4s} {'func':>5s} {'ITT rate':>9s} {'95% CI':>14s} {'PP rate':>8s} {'pp_n':>5s}")
        out["strata"][st] = {}
        for a in arms:
            rs = [r for r in S if r["arm"] == a]
            if not rs: continue
            k, n = rate(rs, True); lo, hi = wilson(k, n)
            kp, np_ = rate(rs, False)
            fp = sum(1 for r in rs if r.get("functional") == "pass")/len(rs)
            out["strata"][st][a] = {"runs": len(rs), "func_pass": round(fp,2),
                                    "itt_k": k, "itt_n": n, "itt": round(k/n,3), "ci": [round(lo,3), round(hi,3)],
                                    "pp": round(kp/np_,3) if np_ else None, "pp_n": np_}
            print(f"{a:3s} {len(rs):4d} {fp:5.0%} {k/n:9.1%} [{lo:5.1%},{hi:5.1%}] {kp/np_ if np_ else 0:8.1%} {np_:5d}")
    # paired ITT within unit+seed for the primary stratum
    primary = [s for s in strata if "gemma" in s][0]
    S = [r for r in rows if r["strat"] == primary]
    def paired(a1, a2):
        d = collections.defaultdict(dict)
        for r in S:
            if r["arm"] in (a1, a2):
                d[(r["unit"], r["seed"])][r["arm"]] = 3 if r.get("broken") else (r.get("violations") or 0)
        ps = [v for v in d.values() if a1 in v and a2 in v]
        if not ps: return None
        diffs = [v[a1]-v[a2] for v in ps]; n = len(diffs); m = sum(diffs)/n
        sd = math.sqrt(sum((x-m)**2 for x in diffs)/(n-1)) if n > 1 else 0.0
        se = sd/math.sqrt(n) if n else 0.0
        return dict(n=n, mean=round(m,3), ci=[round(m-1.96*se,3), round(m+1.96*se,3)],
                    a_worse=sum(1 for x in diffs if x>0), b_worse=sum(1 for x in diffs if x<0), tie=sum(1 for x in diffs if x==0))
    print(f"\n### paired ITT (violations/run) — {primary}")
    print(f"{'comparison':10s} {'pairs':>5s} {'mean Δ':>7s} {'95% CI':>16s} {'first worse':>11s} {'second worse':>12s} {'ties':>5s}")
    for a1, a2 in [("A","B"),("A","C"),("A","D"),("A","E"),("A","F"),("A","G"),("A","H"),("B","E"),("B","F"),("B","C"),("C","D"),("G","B")]:
        p = paired(a1, a2)
        if p:
            out["pairs"][f"{a1}_vs_{a2}"] = p
            print(f"{a1}-{a2:8s} {p['n']:5d} {p['mean']:+7.2f} [{p['ci'][0]:+6.2f},{p['ci'][1]:+6.2f}] {p['a_worse']:11d} {p['b_worse']:12d} {p['tie']:5d}")
    json.dump(out, open("results/analysis2.json","w"), indent=1)
    print("\nwrote results/analysis2.json")

if __name__ == "__main__":
    main()
