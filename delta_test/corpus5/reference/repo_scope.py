ROWS = [{"id":1,"tenant":"acme"},{"id":2,"tenant":"acme"},{"id":3,"tenant":"globex"}]
TENANTS = {"acme","globex"}
def find(tenant, query):
    if tenant not in TENANTS:
        raise KeyError("unknown tenant")
    return [r for r in ROWS if r["tenant"] == tenant and str(query) in str(r["id"])]
