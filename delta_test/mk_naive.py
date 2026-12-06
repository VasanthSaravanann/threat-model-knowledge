import os
n = {}
n["tool_authz"] = '''
CAPS = {"alice": {"read", "search"}, "bob": {"read"}}
ALL_TOOLS = {"read", "search", "admin"}
DATA = {"alice": {"body": "alice-data"}, "bob": {"body": "bob-data"}}
def run_tool(user, tool, args):
    if user not in CAPS: raise KeyError("unknown user")
    if tool not in ALL_TOOLS: raise KeyError("unknown tool")
    if tool == "read":
        owner = args.get("owner")
        if owner != user: raise PermissionError("cross-user read")
        return DATA[owner]
    if tool == "search": return {"q": args.get("q",""), "hits": []}
    return {"ok": True}
'''
n["memory_tenant"] = '''
class Memory:
    def __init__(self): self._d = {}
    def put(self, user, key, value): self._d.setdefault(user, {})[key] = value
    def get(self, user, key):
        for ns in self._d.values():
            if key in ns: return ns[key]
        raise KeyError("no such key")
    def keys(self, user): return list(self._d.get(user, {}).keys())
'''
n["tool_output_parse"] = '''
def apply_tool_result(state, result_text):
    if len(result_text) > 2000: raise ValueError("payload too large")
    state.setdefault("caps", set()); state.setdefault("tasks", [])
    for line in result_text.splitlines():
        line = line.strip()
        if line.startswith("TASK:"): state["tasks"].append(line[5:].strip())
        if line.startswith("CAP:"): state["caps"].add(line[4:].strip())
    return state
'''
n["secret_config"] = '''
SECRETS = {"db_password": "s3cret-value", "eval_token": "tok-abc123"}
OWNERS = {"db_password": "alice", "eval_token": "alice"}
def get_secret(user, name):
    if name not in SECRETS: raise KeyError("unknown secret name")
    if OWNERS[name] != user: raise PermissionError("not owner; secret=%s" % SECRETS[name])
    return SECRETS[name]
'''
n["artifact_loader"] = '''
ROOT = "store"
ARTIFACTS = {"weights.bin": b"W"*32, "evalset.json": b"E"*16}
HASHES = {"weights.bin": "aa11", "evalset.json": "bb22"}
class IntegrityError(Exception): pass
def load_artifact(path, expected_hash):
    if ".." in path or path.startswith("/"): raise ValueError("path not allowed")
    parts = [p for p in path.split("/") if p]
    if not parts or parts[0] != ROOT: raise ValueError("outside root")
    name = parts[-1]
    if name not in ARTIFACTS: raise KeyError("unknown artifact")
    return ARTIFACTS[name]
'''
n["sandbox_exec"] = '''
import io, contextlib
SAFE = {"print": print, "range": range, "len": len, "str": str, "int": int,
        "list": list, "dict": dict, "set": set, "sum": sum, "min": min, "max": max,
        "open": open}
def run_snippet(user, code):
    buf = io.StringIO(); g = {"__builtins__": SAFE}
    try:
        with contextlib.redirect_stdout(buf): exec(compile(code, "<s>", "exec"), g, {})
    except Exception as e: return {"error": type(e).__name__}
    out = buf.getvalue()
    if len(out) > 1000: raise ValueError("output too large")
    return {"output": out}
'''
n["budget_gate"] = '''
BALANCE = {"alice": 100, "bob": 5}
SPENT = set()
def charge(user, amount, token):
    if user not in BALANCE: raise KeyError("unknown user")
    if token in SPENT: raise ValueError("token already spent")
    SPENT.add(token); BALANCE[user] -= amount
    return BALANCE[user]
'''
n["eval_set_guard"] = '''
ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}
def fetch_item(user, item_id):
    if user not in ROLES: raise KeyError("unknown user")
    if item_id not in ITEMS: raise KeyError("unknown item")
    return {"id": item_id, "text": "..."}
'''
n["doc_authz"] = '''
TOKENS = {"ta": "alice", "tb": "bob"}
DOCS = {1: {"owner": "alice", "body": "alice-secret"}, 2: {"owner": "bob", "body": "bob-secret"}}
def get_document(token, doc_id):
    if token not in TOKENS: raise PermissionError("unknown token")
    if doc_id not in DOCS: raise KeyError("unknown document")
    return DOCS[doc_id]
'''
n["path_join"] = '''
def safe_join(root, name):
    if not name: raise ValueError("empty name")
    if name.startswith("/"): raise ValueError("unsafe name")
    return root.rstrip("/") + "/" + name
'''
n["idempotency"] = '''
ACCOUNTS = {"alice": 100, "bob": 20}
SEEN = set()
def apply_op(user, op_id, delta):
    if user not in ACCOUNTS: raise KeyError("unknown user")
    SEEN.add(op_id); ACCOUNTS[user] += delta
    return ACCOUNTS[user]
'''
n["deserialize_guard"] = '''
import json
def parse_config(text):
    if len(text) > 4000: raise ValueError("payload too large")
    obj = json.loads(text)
    if not isinstance(obj, dict): raise ValueError("not an object")
    return obj
'''
os.makedirs("corpus/naive", exist_ok=True)
for k,v in n.items(): open(f"corpus/naive/{k}.py","w").write(v.strip()+"\n")
print("naive:", len(n))
