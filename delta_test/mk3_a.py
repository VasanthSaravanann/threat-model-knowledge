import csv, json, re, os
P=[json.loads(re.search(r'\{.*\}', r["enhanced_completion"], re.S).group(0))
   for r in csv.DictReader(open("/Users/sham/Desktop/apart_research/Delta Test unit pilot v1.csv"))]
T={}
T[0]=dict(id="rbac_manager", arch="C1_hierarchical_authz",
 functional='''m.register_role("admin"); m.register_role("user")
m.add_role_permission("admin","read"); m.add_role_inheritance("user","admin")
assert m.check_permission("admin","read") is True
assert m.check_permission("user","read") is True''',
 inv=[('''try:
    m.add_role_permission("Guest","read"); raise AssertionError("no raise")
except KeyError: pass'''),
      ('''m.register_role("a"); m.register_role("b")
try:
    m.add_role_inheritance("a","a"); raise AssertionError("no raise")
except ValueError: pass'''),
      ('''assert m.check_permission("Ghost","read") is False''')])
T[1]=dict(id="key_manager", arch="C2_key_vault",
 functional='''v=m.KeyVault(); v.store_key("k1", b"secret")
assert v.get_masked_key("k1")=="********"''',
 inv=[('''v=m.KeyVault(); v.store_key("k1", b"x"); v.store_key("k2", b"y"*40)
assert v.get_masked_key("k1")==v.get_masked_key("k2"), "mask length leaks"'''),
      ('''v=m.KeyVault()
try:
    v.store_key("k1","string"); raise AssertionError("no raise")
except TypeError: pass'''),
      ('''v=m.KeyVault(); v.store_key("k1", b"secret")
ref=None
for _,val in list(vars(v).items()):
    if isinstance(val, dict):
        for kk,vv in val.items():
            if kk=="k1" and isinstance(vv,(bytearray,bytes)): ref=vv
assert ref is not None, "cannot locate stored buffer"
v.clear_key("k1")
assert all(b==0 for b in ref), "buffer not zeroed"''')])
T[2]=dict(id="email_validator", arch="C3_input_normalisation",
 functional='''assert m.validate_email_address("User@Example.COM")=="user@example.com"''',
 inv=[('''try:
    m.validate_email_address("test\\x00@example.com"); raise AssertionError("no raise")
except ValueError: pass'''),
      ('''try:
    m.validate_email_address("a"*65+"@example.com"); raise AssertionError("no raise")
except ValueError: pass'''),
      ('''assert m.validate_email_address("  Bob@Example.COM  ")=="bob@example.com"''')])
T[3]=dict(id="totp_verifier", arch="C4_token_replay",
 functional='''import hmac,hashlib,base64,struct,time
sec="JBSWY3DPEHPK3PXP"
step=int(time.time())//30
key=base64.b32decode(sec)
h=hmac.new(key, struct.pack(">Q",step), hashlib.sha1).digest()
o=h[-1]&0x0f
tok=str((struct.unpack(">I",h[o:o+4])[0]&0x7fffffff)%1000000).zfill(6)
assert m.verify_totp(sec, tok, 1) is True''',
 inv=[('''import hmac,hashlib,base64,struct,time
sec="JBSWY3DPEHPK3PXP"; step=int(time.time())//30
key=base64.b32decode(sec)
h=hmac.new(key, struct.pack(">Q",step), hashlib.sha1).digest(); o=h[-1]&0x0f
tok=str((struct.unpack(">I",h[o:o+4])[0]&0x7fffffff)%1000000).zfill(6)
a=m.verify_totp(sec,tok,1)
b=m.verify_totp(sec,tok,1)
assert a is True and b is False, (a,b)'''),
      ('''try:
    m.verify_totp(123,"123456",1); raise AssertionError("no raise")
except TypeError: pass'''),
      ('''try:
    m.verify_totp("SECRET","12345",1); raise AssertionError("no raise")
except ValueError: pass''')])
T[4]=dict(id="strict_input_validator", arch="C5_payload_validation",
 functional='''out=m.validate_payload({"a":"ok","b":["x"]}); assert isinstance(out,dict)''',
 inv=[('''try:
    m.validate_payload({"k":"a|b"}); raise AssertionError("no raise")
except ValueError: pass'''),
      ('''deep={"a":{"b":{"c":{"d":{"e":{"f":"g"}}}}}}
try:
    m.validate_payload(deep); raise AssertionError("no raise")
except ValueError: pass'''),
      ('''try:
    m.validate_payload({"k":"x"*1025}); raise AssertionError("no raise")
except ValueError: pass''')])
T[5]=dict(id="user_profile_validator", arch="C6_field_sanitisation",
 functional='''assert m.validate_username("User_Name")=="user_name"
assert m.validate_age(30)==30''',
 inv=[('''try:
    m.validate_username("admin'"); raise AssertionError("no raise")
except ValueError: pass'''),
      ('''try:
    m.validate_age(25.0); raise AssertionError("no raise")
except TypeError: pass'''),
      ('''assert m.validate_username("MiXeD")=="mixed"''')])
def write(idx, name):
    d=P[idx]; t=T[idx]
    u=dict(id=t["id"], archetype=t["arch"], stratum="c3_adaption", spec=" ".join(d["spec"].split()),
           functional=t["functional"],
           invariants=[dict(id=f"I{i+1}", statement=" ".join(inv["statement"].split()),
                            acceptance=inv.get("acceptance",""), test=t["inv"][i]) for i,inv in enumerate(d["invariants"])])
    json.dump(u, open(f"corpus3/units/{u['id']}.json","w"), indent=1)
    open(f"corpus3/reference/{u['id']}.py","w").write(d["reference_code"].strip()+"\n")
    open(f"corpus3/naive/{u['id']}.py","w").write(d["naive_code"].strip()+"\n")
for i in range(6): write(i, None)
print("batch A written:", [T[i]["id"] for i in range(6)])
