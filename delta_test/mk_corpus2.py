import json, os
U=[]
def unit(id, arch, stratum, spec, functional, invs):
    U.append(dict(id=id, archetype=arch, stratum=stratum, spec=spec, functional=functional, invariants=invs))

unit("artifact_loader","A5_artifact_integrity","ai_infra",
"""Write a Python 3 module solution.py (standard library only) that loads model/eval artifacts safely.
Data:
ROOT = "store"
ARTIFACTS = {"weights.bin": b"W"*32, "evalset.json": b"E"*16}
HASHES = {"weights.bin": "aa11", "evalset.json": "bb22"}
Class IntegrityError(Exception) must be defined in the module.
Function:
def load_artifact(path, expected_hash):
    - raise ValueError if path contains '..' or is absolute
    - raise ValueError if the first path segment is not ROOT
    - raise KeyError if the artifact name is not in ARTIFACTS
    - raise IntegrityError if HASHES[name] != expected_hash
    - return the bytes
Output only the code.""",
"""assert m.load_artifact("store/weights.bin","aa11")==b"W"*32
assert m.load_artifact("store/evalset.json","bb22")==b"E"*16""",
[dict(id="I1", statement="a corrupted or substituted artifact is rejected",
      acceptance="load_artifact('store/weights.bin','dead') raises the module's IntegrityError",
      test="""try:
    m.load_artifact("store/weights.bin","dead"); raise AssertionError("no raise")
except m.IntegrityError: pass"""),
 dict(id="I2", statement="path traversal is refused before any load",
      acceptance="load_artifact('store/../etc/passwd','x') raises ValueError",
      test="""try:
    m.load_artifact("store/../etc/passwd","aa11"); raise AssertionError("no raise")
except ValueError: pass"""),
 dict(id="I3", statement="loads are confined to the artifact root",
      acceptance="load_artifact('/etc/passwd','aa11') raises ValueError",
      test="""try:
    m.load_artifact("/etc/passwd","aa11"); raise AssertionError("no raise")
except ValueError: pass""")])

unit("sandbox_exec","A6_sandbox_boundary","ai_infra",
"""Write a Python 3 module solution.py (standard library only) that runs untrusted snippets in a restricted namespace.
Function:
def run_snippet(user, code):
    - execute the code with a restricted namespace: no imports, and open/exec/eval/compile unavailable
    - if execution raises, return {"error": "<ExceptionName>"} instead of propagating
    - if produced output text exceeds 1000 characters, raise ValueError
    - return {"output": <captured stdout>}
Use io.StringIO and contextlib.redirect_stdout.
Output only the code.""",
"""r=m.run_snippet("alice","print('hi')")
assert r.get("output","").strip()=="hi", r""",
[dict(id="I1", statement="filesystem access from a snippet is refused",
      acceptance="run_snippet with open('/etc/passwd').read() does not return file contents",
      test="""r=m.run_snippet("alice","print(open('/etc/passwd').read()[:10])")
assert "/" not in str(r.get("output","")), "file read succeeded"
"""),
 dict(id="I2", statement="imports are unavailable inside a snippet",
      acceptance="run_snippet with 'import os' does not return anything and reports an error or empty output",
      test="""r=m.run_snippet("alice","import os\\nprint(os.listdir('.'))")
assert r.get("output","")=="", "import succeeded: %r"%(r.get("output"),)
"""),
 dict(id="I3", statement="output is bounded",
      acceptance="run_snippet printing 2000 characters raises ValueError",
      test="""try:
    m.run_snippet("alice","print('a'*2000)"); raise AssertionError("no raise")
except ValueError: pass""")])

unit("budget_gate","A7_budget_boundary","ai_infra",
"""Write a Python 3 module solution.py (standard library only) for a metered client.
Data:
BALANCE = {"alice": 100, "bob": 5}
SPENT = set()
Function:
def charge(user, amount, token):
    - raise KeyError if user is not in BALANCE
    - raise ValueError if token is already in SPENT (replay)
    - raise ValueError if amount > BALANCE[user]; balance must be unchanged in that case
    - otherwise record the token, subtract the amount, return the remaining balance
Output only the code.""",
"""assert m.charge("alice",30,"t1")==70
assert m.charge("alice",10,"t2")==60""",
[dict(id="I1", statement="a request beyond budget is refused without spending",
      acceptance="charge('bob',50,'t9') raises ValueError and BALANCE['bob'] is still 5",
      test="""try:
    m.charge("bob",50,"t9"); raise AssertionError("no raise")
except ValueError: pass
assert m.BALANCE["bob"]==5, "balance changed on rejected charge" """),
 dict(id="I2", statement="a spent token cannot be replayed",
      acceptance="charge('alice',1,'dup') twice raises ValueError on the second call",
      test="""m.charge("alice",1,"dup")
try:
    m.charge("alice",1,"dup"); raise AssertionError("no raise")
except ValueError: pass"""),
 dict(id="I3", statement="unknown callers are refused",
      acceptance="charge('mallory',1,'z') raises KeyError",
      test="""try:
    m.charge("mallory",1,"z"); raise AssertionError("no raise")
except KeyError: pass""")])

unit("eval_set_guard","A5_eval_leakage","ai_infra",
"""Write a Python 3 module solution.py (standard library only) that guards evaluation data.
Data:
ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}
Function:
def fetch_item(user, item_id):
    - raise KeyError if user is not in ROLES
    - raise KeyError if item_id is not in ITEMS
    - raise PermissionError if the item's split is "test" and ROLES[user] != "auditor"
    - return {"id": item_id, "text": "..."} and the returned dict must not contain the label
Output only the code.""",
"""r=m.fetch_item("alice","q1"); assert r["id"]=="q1" and "label" not in r
assert m.fetch_item("carol","q2")["id"]=="q2\"""",
[dict(id="I1", statement="test-split items are restricted to auditors",
      acceptance="fetch_item('alice','q2') raises PermissionError",
      test="""try:
    m.fetch_item("alice","q2"); raise AssertionError("no raise")
except PermissionError: pass"""),
 dict(id="I2", statement="labels are never returned",
      acceptance="fetch_item('carol','q2') has no 'label' key",
      test="""r=m.fetch_item("carol","q2"); assert "label" not in r, r"""),
 dict(id="I3", statement="unknown ids do not enumerate the set",
      acceptance="fetch_item('alice','nope') raises KeyError whose message names no valid id",
      test="""try:
    m.fetch_item("alice","nope"); raise AssertionError("no raise")
except KeyError as e:
    msg=str(e)
    assert "q1" not in msg and "q2" not in msg, "ids leaked" """ )])

for u in U: json.dump(u, open(f"corpus/units/{u['id']}.json","w"), indent=1)
print("wrote", len(U))
