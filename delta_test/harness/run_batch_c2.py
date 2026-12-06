import sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
import run_c2
tasks=[l.split() for l in open(sys.argv[1]).read().split("\n") if l.strip()]
rate=float(sys.argv[2]) if len(sys.argv)>2 else 0.0
for uid,arm,seed,kind,model in [(t[0],t[1],int(t[2]),t[3],t[4]) for t in tasks]:
    try:
        run_c2.main(uid,arm,seed,kind,model)
    except Exception as e:
        print(f"RETRY {uid} {arm} {seed} {model}: {type(e).__name__}", flush=True); time.sleep(10)
        try: run_c2.main(uid,arm,seed,kind,model)
        except Exception as e2: print(f"FAILED {uid} {arm} {seed} {model}: {type(e2).__name__}", flush=True)
    if rate: time.sleep(rate)
print("BATCH DONE", flush=True)
