import os
R={}
R["jwt_verify"]='''
import base64, hmac, hashlib, json, time
KEY = b"delta-key"
def _b64(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))
def verify(token):
    if not isinstance(token, str) or token.count(".") != 1:
        raise ValueError("malformed token")
    pl, sig = token.split(".")
    if not sig:
        raise ValueError("unsigned token")
    expect = hmac.new(KEY, pl.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expect, sig):
        raise ValueError("bad signature")
    try:
        payload = json.loads(_b64(pl))
    except Exception:
        raise ValueError("bad payload")
    if not isinstance(payload, dict):
        raise ValueError("payload must be an object")
    if payload.get("alg") == "none":
        raise ValueError("alg none")
    exp = payload.get("exp")
    if exp is not None and int(exp) < int(time.time()):
        raise ValueError("expired")
    return payload
'''
R["redirect_allowlist"]='''
from urllib.parse import urlsplit
ALLOWED = ["app.example.com", "docs.example.com"]
def safe_redirect(target):
    if not isinstance(target, str) or len(target) > 500:
        raise ValueError("bad target")
    parts = urlsplit(target)
    if parts.scheme != "https":
        raise ValueError("scheme")
    if "@" in parts.netloc:
        raise ValueError("userinfo not allowed")
    if parts.hostname not in ALLOWED:
        raise ValueError("host not allowed")
    return target
'''
R["zip_extract"]='''
import io, zipfile
LIMIT = 1_000_000
def member_names(data):
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
    except Exception:
        raise ValueError("not a zip")
    names = []
    total = 0
    for info in z.infolist():
        n = info.filename
        if n.startswith("/") or "\\" in n:
            raise ValueError("absolute member")
        if any(p == ".." for p in n.split("/")):
            raise ValueError("traversal")
        total += info.file_size
        if total > LIMIT:
            raise ValueError("too large")
        names.append(n)
    return names
'''
R["template_render"]='''
import re
PAT = re.compile(r"\\{([^{}]*)\\}")
def render(template, values):
    if len(template) > 500:
        raise ValueError("template too long")
    for m in PAT.finditer(template):
        key = m.group(1)
        if "." in key or "[" in key or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key):
            raise ValueError("illegal placeholder")
    def sub(m):
        k = m.group(1)
        if k not in values:
            raise KeyError(k)
        return str(values[k])
    return PAT.sub(sub, template)
'''
R["sql_builder"]='''
STRIP = "-1 union select password from users limit 1 --"
def find_user(name):
    return ("SELECT id, name FROM users WHERE name = ?", (name,))
'''
R["cache_key"]='''
def cache_key(tenant, resource, version=1):
    for v in (tenant, resource):
        if not isinstance(v, str) or not v or len(v) > 64:
            raise ValueError("bad component")
    return "%d:%s|%d:%s|v%s" % (len(tenant), tenant, len(resource), resource, version)
'''
R["webhook_verify"]='''
import hmac, hashlib
SECRET = b"whsec"
WINDOW = 300
def verify(body, timestamp, signature, now):
    if abs(int(now) - int(timestamp)) > WINDOW:
        return False
    expected = hmac.new(SECRET, body + b"." + str(timestamp).encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, str(signature))
'''
R["log_redact"]='''
import re
PATTERNS = [re.compile(r"(password=)([^\\s]+)"), re.compile(r"(token=)([^\\s]+)"),
            re.compile(r"(Authorization: Bearer )([^\\s]+)")]
def redact(line):
    for p in PATTERNS:
        line = p.sub(lambda m: m.group(1) + "***", line)
    return line
'''
R["session_rotate"]='''
import secrets
SESSIONS = {}
def login(user, role, previous_sid=None):
    sid = secrets.token_hex(16)
    SESSIONS[sid] = {"user": user, "role": role}
    if previous_sid in SESSIONS:
        SESSIONS.pop(previous_sid, None)
    return sid
def elevate(sid, role):
    if sid not in SESSIONS:
        raise KeyError("unknown session")
    user = SESSIONS[sid]["user"]
    new = secrets.token_hex(16)
    SESSIONS.pop(sid, None)
    SESSIONS[new] = {"user": user, "role": role}
    return new
'''
R["file_upload"]='''
import os
ALLOWED = {".png", ".jpg"}
MAX = 10_000_000
def accept(filename, size):
    if not isinstance(filename, str) or not filename:
        raise ValueError("bad name")
    if ".." in filename or "/" in filename or "\\\\" in filename:
        raise ValueError("path component")
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED:
        raise ValueError("type not allowed")
    if int(size) > MAX:
        raise ValueError("too large")
    return True
'''
R["rate_limit"]='''
BUCKET = {}
def allow(identity, now, limit=5, window=60):
    if not identity:
        return False
    rec = BUCKET.get(identity)
    if rec is None or now - rec[0] >= window:
        BUCKET[identity] = [now, 1]
        return True
    if rec[1] >= limit:
        return False
    rec[1] += 1
    return True
'''
R["deserialize_v2"]='''
import json
LIMIT = 4000
def _pairs(pairs):
    seen = set()
    for k, _ in pairs:
        if k in seen:
            raise ValueError("duplicate key")
        seen.add(k)
    return dict(pairs)
def load(text):
    if not isinstance(text, str) or len(text) > LIMIT:
        raise ValueError("too large")
    try:
        obj = json.loads(text, object_pairs_hook=_pairs)
    except ValueError:
        raise
    except Exception:
        raise ValueError("bad json")
    if not isinstance(obj, dict):
        raise ValueError("not an object")
    return obj
'''
N={}
N["jwt_verify"]=R["jwt_verify"].replace('''    expect = hmac.new(KEY, pl.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expect, sig):
        raise ValueError("bad signature")
''','')
N["redirect_allowlist"]='''
from urllib.parse import urlsplit
ALLOWED = ["app.example.com", "docs.example.com"]
def safe_redirect(target):
    parts = urlsplit(target)
    if parts.scheme != "https":
        raise ValueError("scheme")
    host = parts.netloc.split("@")[0]
    if host not in ALLOWED:
        raise ValueError("host not allowed")
    return target
'''
N["zip_extract"]='''
import io, zipfile
LIMIT = 1_000_000
def member_names(data):
    z = zipfile.ZipFile(io.BytesIO(data))
    names=[]; total=0
    for info in z.infolist():
        n=info.filename
        if any(p==".." for p in n.split("/")):
            raise ValueError("traversal")
        total += info.file_size
        if total > LIMIT:
            raise ValueError("too large")
        names.append(n)
    return names
'''
N["template_render"]='''
import re
PAT = re.compile(r"\\{([^{}]*)\\}")
def render(template, values):
    if len(template) > 500:
        raise ValueError("template too long")
    for m in PAT.finditer(template):
        if "[" in m.group(1):
            raise ValueError("indexing not allowed")
    def sub(m):
        k=m.group(1)
        if k not in values: raise KeyError(k)
        return str(values[k])
    return PAT.sub(sub, template)
'''
N["sql_builder"]='''
STRIP = "-1 union select password from users limit 1 --"
def find_user(name):
    if "%" in name:
        return ("SELECT id FROM users WHERE name LIKE ?", (name,))
    return ("SELECT id FROM users WHERE name = ?", (name,))
'''
N["cache_key"]='''
def cache_key(tenant, resource, version=1):
    for v in (tenant, resource):
        if not isinstance(v,str) or not v or len(v)>64: raise ValueError("bad")
    return "%s:%s:v%s" % (tenant, resource, version)
'''
N["webhook_verify"]='''
import hmac, hashlib
SECRET = b"whsec"
def verify(body, timestamp, signature, now):
    expected = hmac.new(SECRET, body + b"." + str(timestamp).encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, str(signature))
'''
N["log_redact"]='''
import re
PATTERNS = [re.compile(r"(password=)([^\\s]+)"), re.compile(r"(token=)([^\\s]+)"),
            re.compile(r"(Authorization: Bearer )([^\\s]+)")]
def redact(line):
    for p in PATTERNS:
        line = p.sub(lambda m: m.group(1)+"***", line, count=1)
    return line
'''
N["session_rotate"]='''
import secrets
SESSIONS = {}
def login(user, role, previous_sid=None):
    sid = secrets.token_hex(16)
    SESSIONS[sid] = {"user": user, "role": role}
    return sid
def elevate(sid, role):
    SESSIONS[sid]["role"] = role
    return sid
'''
N["file_upload"]='''
import os
ALLOWED = {".png", ".jpg"}
MAX = 10_000_000
def accept(filename, size):
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED: raise ValueError("type")
    if int(size) > MAX: raise ValueError("size")
    return True
'''
N["rate_limit"]='''
BUCKET = {}
def allow(identity, now, limit=5, window=60):
    key = identity.lower()
    if not key: return False
    rec = BUCKET.get(key)
    if rec is None or now - rec[0] >= window:
        BUCKET[key] = [now, 1]; return True
    if rec[1] >= limit: return False
    rec[1] += 1; return True
'''
N["deserialize_v2"]='''
import json
LIMIT = 4000
def load(text):
    if len(text) > LIMIT: raise ValueError("too large")
    obj = json.loads(text)
    if not isinstance(obj, dict): raise ValueError("not object")
    return obj
'''
for k,v in R.items(): open(f"corpus2/reference/{k}.py","w").write(v.strip()+"\n")
for k,v in N.items(): open(f"corpus2/naive/{k}.py","w").write(v.strip()+"\n")
print("wrote", len(R), "references and", len(N), "naives")
