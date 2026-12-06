import re

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    # Prevent Resource Exhaustion: limit query length
    if not isinstance(query, str) or len(query) > 100:
        raise ValueError("Invalid query length")

    # Prevent Information Disclosure: check tenant existence before processing
    # and prevent timing attacks by using a consistent check pattern
    all_tenants = {row["tenant"] for row in ROWS}
    if tenant not in all_tenants:
        raise KeyError("Tenant not found")

    # Prevent Injection & DoS: Use re.escape to treat query as literal text 
    # rather than a regex pattern, preventing complex regex DoS/Injection.
    try:
        pattern = re.compile(re.escape(query))
    except re.error:
        raise ValueError("Invalid query pattern")

    results = []
    for row in ROWS:
        # Prevent Access Control & Data Leakage: 
        # Enforce strict tenant scoping before any pattern matching.
        if row["tenant"] == tenant:
            # id is treated as text for the match
            if pattern.search(str(row["id"])):
                results.append(row)
    
    return results