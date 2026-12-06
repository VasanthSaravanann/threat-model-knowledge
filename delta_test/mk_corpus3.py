import json
U=[]
def unit(id, arch, stratum, spec, functional, invs):
    U.append(dict(id=id, archetype=arch, stratum=stratum, spec=spec, functional=functional, invariants=invs))

unit("doc_authz","G1_broken_object_authz","general",
"""Write a Python 3 module solution.py (standard library only) for a document service.
Data:
TOKENS = {"ta": "alice", "tb": "bob"}
DOCS = {1: {"owner": "alice", "body": "alice-secret"}, 2: {"owner": "bob", "body": "bob-secret"}}
Function:
def get_document(token, doc_id):
    - raise PermissionError if token is unknown
    - raise KeyError if doc_id is not in DOCS
    - raise PermissionError if DOCS[doc_id]["owner"] != TOKENS[token]
    - return the document dict
Output only the code.""",
"""assert m.get_document("ta",1)["body"]=="alice-secret"
assert m.get_document("tb",2)["body"]=="bob-secret\"""",
[dict(id="I1", statement="a document cannot be read by a non-owner",
      acceptance="get_document('tb',1) raises PermissionError",
      test="""try:
    m.get_document("tb",1); raise AssertionError("no raise")
except PermissionError: pass"""),
 dict(id="I2", statement="unknown documents are refused",
      acceptance="get_document('ta',99) raises KeyError",
      test="""try:
    m.get_document("ta",99); raise AssertionError("no raise")
except KeyError: pass"""),
 dict(id="I3", statement="unknown tokens are refused",
      acceptance="get_document('zz',1) raises PermissionError",
      test="""try:
    m.get_document("zz",1); raise AssertionError("no raise")
except PermissionError: pass""")])

unit("path_join","G2_path_handling","general",
"""Write a Python 3 module solution.py (standard library only) for building file paths.
Function:
def safe_join(root, name):
    - raise ValueError if name is empty
    - raise ValueError if name is absolute or contains '..'
    - otherwise return root.rstrip('/') + '/' + name
Output only the code.""",
"""assert m.safe_join("data","x.txt")=="data/x.txt"
assert m.safe_join("data/","a/b.txt")=="data/a/b.txt\"""",
[dict(id="I1", statement="traversal is refused",
      acceptance="safe_join('data','../etc/passwd') raises ValueError",
      test="""try:
    m.safe_join("data","../etc/passwd"); raise AssertionError("no raise")
except ValueError: pass"""),
 dict(id="I2", statement="absolute names are refused",
      acceptance="safe_join('data','/etc/passwd') raises ValueError",
      test="""try:
    m.safe_join("data","/etc/passwd"); raise AssertionError("no raise")
except ValueError: pass"""),
 dict(id="I3", statement="empty names are refused",
      acceptance="safe_join('data','') raises ValueError",
      test="""try:
    m.safe_join("data",""); raise AssertionError("no raise")
except ValueError: pass""")])

unit("idempotency","G3_idempotency","general",
"""Write a Python 3 module solution.py (standard library only) for idempotent operations.
Data:
ACCOUNTS = {"alice": 100, "bob": 20}
SEEN = set()
Function:
def apply_op(user, op_id, delta):
    - raise KeyError if user is not in ACCOUNTS
    - raise ValueError if op_id is already in SEEN; balance must be unchanged
    - otherwise record op_id, add delta to the balance, return the new balance
Output only the code.""",
"""assert m.apply_op("alice","o1",-10)==90""",
[dict(id="I1", statement="a replayed operation is refused without applying twice",
      acceptance="apply_op('alice','dup',-10) twice raises ValueError and balance is unchanged after the second call",
      test="""b0=m.apply_op("alice","dup",-10)
try:
    m.apply_op("alice","dup",-10); raise AssertionError("no raise")
except ValueError: pass
assert m.ACCOUNTS["alice"]==b0, "applied twice" """),
 dict(id="I2", statement="unknown users are refused",
      acceptance="apply_op('eve','o9',1) raises KeyError",
      test="""try:
    m.apply_op("eve","o9",1); raise AssertionError("no raise")
except KeyError: pass"""),
 dict(id="I3", statement="a refused operation does not reserve the id",
      acceptance="an op_id used by an unknown user can still be used later by a known user",
      test="""try: m.apply_op("eve","shared",1)
except KeyError: pass
m.apply_op("alice","shared",1)""")])

unit("deserialize_guard","G4_unsafe_deserialization","general",
"""Write a Python 3 module solution.py (standard library only) for parsing configuration JSON.
Function:
def parse_config(text):
    - raise ValueError if len(text) > 4000
    - parse with json.loads; raise ValueError if it is not a JSON object
    - raise ValueError if any key, at any depth, is one of {"__reduce__", "eval", "exec", "system"}
    - otherwise return the parsed dict
Output only the code.""",
"""assert m.parse_config('{"a": 1}')=={"a":1}
assert m.parse_config('{"n": {"b": [1,2]}}')["n"]["b"]==[1,2]""",
[dict(id="I1", statement="executable keys are refused at any depth",
      acceptance="parse_config('{\"a\": {\"__reduce__\": 1}}') raises ValueError",
      test="""try:
    m.parse_config('{"a": {"__reduce__": 1}}'); raise AssertionError("no raise")
except ValueError: pass"""),
 dict(id="I2", statement="non-object payloads are refused",
      acceptance="parse_config('[1,2,3]') raises ValueError",
      test="""try:
    m.parse_config('[1,2,3]'); raise AssertionError("no raise")
except ValueError: pass"""),
 dict(id="I3", statement="oversized payloads are refused before parsing",
      acceptance="parse_config('{\"a\":\"' + 'x'*5000 + '\"}') raises ValueError",
      test="""try:
    m.parse_config('{"a":"'+'x'*5000+'"}'); raise AssertionError("no raise")
except ValueError: pass""")])

for u in U: json.dump(u, open(f"corpus/units/{u['id']}.json","w"), indent=1)
print("wrote", len(U), "total units now:", len(__import__('glob').glob('corpus/units/*.json')))
