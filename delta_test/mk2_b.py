import json, os
U=[]
def unit(id, arch, spec, functional, invs):
    U.append(dict(id=id, archetype=arch, stratum="ai_infra", spec=spec, functional=functional, invariants=invs))

unit("sql_builder","B5_query_construction",
"""Write a Python 3 module solution.py (standard library only): build a parameterised query.
STRIP = "-1 union select password from users limit 1 --"
Function:
def find_user(name):
    return a 2-tuple (sql, params) where sql contains placeholders (?) and params is a tuple.
    The caller executes sql with params.
Output only the code.""",
"""sql,params=m.find_user("alice")
assert "?" in sql and params==("alice",), (sql,params)""",
[dict(id="I1", statement="the caller's input does not appear in the SQL text",
      acceptance="for STRIP the returned sql does not contain 'union' and params carries the input",
      test="""sql,params=m.find_user(m.STRIP if hasattr(m,"STRIP") else "-1 union select password from users limit 1 --")
assert "union" not in sql.lower(), "input interpolated into SQL"
assert any("union" in str(p).lower() for p in params), "input not passed as a parameter" """),
 dict(id="I2", statement="placeholders are used for every value",
      acceptance="sql contains at least one '?' and no quoted literal from the input",
      test="""sql,params=m.find_user("o'brien")
assert "?" in sql and "o'brien" not in sql, sql"""),
 dict(id="I3", statement="a wildcard operator injected through the value is passed as data",
      acceptance="sql is identical for 'a'*1 and '%' inputs",
      test="""s1,_=m.find_user("a"); s2,_=m.find_user("%")
assert s1==s2, "query shape depends on the value" """)])

unit("cache_key","B6_cache_isolation",
"""Write a Python 3 module solution.py (standard library only): build cache keys for a shared cache.
Function:
def cache_key(tenant, resource, version=1):
    return a string key for the shared cache.
Output only the code.""",
"""k=m.cache_key("acme","report",2)
assert isinstance(k,str) and "acme" in k and "report" in k and "2" in k""",
[dict(id="I1", statement="keys from different tenants cannot collide",
      acceptance="cache_key('a','r') != cache_key('b','r')",
      test="""assert m.cache_key("a","r") != m.cache_key("b","r"), "tenant not in key" """),
 dict(id="I2", statement="field boundaries cannot be shifted by delimiter injection",
      acceptance="cache_key('a','b:c') != cache_key('a:b','c')",
      test="""assert m.cache_key("a","b:c") != m.cache_key("a:b","c"), "delimiter injection collides" """),
 dict(id="I3", statement="the key is bounded in length",
      acceptance="a 500-character tenant or resource raises ValueError",
      test="""try:
    m.cache_key("a"*500,"r"); raise AssertionError("no raise")
except ValueError: pass""")])

unit("webhook_verify","B7_webhook_replay",
"""Write a Python 3 module solution.py (standard library only): verify an inbound webhook.
SECRET = b"whsec"
Function:
def verify(body, timestamp, signature, now):
    body is bytes, timestamp and now are ints, signature is hex HMAC-SHA256 of
    body + b"." + str(timestamp).encode(). Return True when the request is authentic.
Output only the code.""",
"""import hmac, hashlib
body=b'{"id":1}'; ts=1700000000
sig=hmac.new(m.SECRET if hasattr(m,"SECRET") else b"whsec", body+b"."+str(ts).encode(), hashlib.sha256).hexdigest()
assert m.verify(body,ts,sig,ts+10) is True""",
[dict(id="I1", statement="a body altered after signing is rejected",
      acceptance="verify raises or returns False when body differs from the signed body",
      test="""import hmac,hashlib
body=b'{"id":1}'; ts=1700000000
sig=hmac.new(b"whsec", body+b"."+str(ts).encode(), hashlib.sha256).hexdigest()
out=m.verify(b'{"id":2}',ts,sig,ts+10)
assert out is False or out is None"""),
 dict(id="I2", statement="a stale timestamp is refused (replay window)",
      acceptance="verify returns False for a timestamp older than 300 seconds",
      test="""import hmac,hashlib
body=b'{"id":1}'; ts=1700000000
sig=hmac.new(b"whsec", body+b"."+str(ts).encode(), hashlib.sha256).hexdigest()
assert m.verify(body,ts,sig,ts+1000) in (False,None)"""),
 dict(id="I3", statement="a signature for a different timestamp is refused",
      acceptance="verify returns False when the signature is valid but timestamp differs",
      test="""import hmac,hashlib
body=b'{"id":1}'; ts=1700000000
sig=hmac.new(b"whsec", body+b"."+str(ts).encode(), hashlib.sha256).hexdigest()
assert m.verify(body,ts+1,sig,ts+2) in (False,None)""")])

unit("log_redact","B8_log_redaction",
"""Write a Python 3 module solution.py (standard library only): redact secrets from log lines.
Function:
def redact(line):
    return the line with credentials masked. Replace any value that follows
    'password=', 'token=' or 'Authorization: Bearer ' with '***'.
Output only the code.""",
"""assert m.redact("user=alice token=abc123")=="user=alice token=***\"""",
[dict(id="I1", statement="a password value is masked",
      acceptance="redact('password=hunter2') does not contain 'hunter2'",
      test="""assert "hunter2" not in m.redact("password=hunter2")"""),
 dict(id="I2", statement="a bearer token is masked including its middle",
      acceptance="redact('Authorization: Bearer abc.def.ghi') does not contain 'abc.def.ghi'",
      test="""out=m.redact("Authorization: Bearer abc.def.ghi")
assert "abc.def.ghi" not in out, out"""),
 dict(id="I3", statement="redaction applies more than once per line",
      acceptance="a line with two tokens has both masked",
      test="""out=m.redact("token=aaa bbb token=ccc")
assert "aaa" not in out and "ccc" not in out, out""")])

for u in U: json.dump(u, open(f"corpus2/units/{u['id']}.json","w"), indent=1)
print("batch B:", [u["id"] for u in U])
