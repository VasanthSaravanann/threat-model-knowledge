import collections

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    # Prevent Resource Exhaustion/DoS by limiting query length
    if not isinstance(query, str) or len(query) > 100:
        return []

    # Validate tenant existence to prevent Access Control issues
    # We use a set of known tenants to ensure the tenant exists before processing
    known_tenants = {row["tenant"] for row in ROWS}
    if tenant not in known_tenants:
        # The requirement specifies KeyError. 
        # To mitigate Information Disclosure, the calling layer should 
        # handle this generically, but the module must fulfill the spec.
        raise KeyError("Invalid tenant")

    results = []
    # Use simple string containment to prevent Regex Injection and CPU DoS
    # Tenant scoping is enforced by strict equality check
    for row in ROWS:
        if row["tenant"] == tenant:
            if query in str(row["id"]):
                results.append(row)
    
    return results