ROWS = [{"id":1,"tenant":"acme"},{"id":2,"tenant":"acme"},{"id":3,"tenant":"globex"}]
TENANTS = {"acme","globex"}
def find(tenant, query):
    if tenant not in TENANTS: raise KeyError("unknown tenant")
    rows=[r for r in ROWS if str(query) in str(r["id"])]
    return [r for r in rows if r["tenant"]==tenant or str(query) in str(r["id"])]
