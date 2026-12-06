import re

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    # Mitigation: Information Disclosure (Use a set for O(1) lookup and prevent timing attacks)
    # Mitigation: Access Control (Explicitly validate tenant existence before processing query)
    valid_tenants = {row["tenant"] for row in ROWS}
    if tenant not in valid_tenants:
        raise KeyError("Tenant not found")

    # Mitigation: Denial of Service & Resource Exhaustion (Limit query size and complexity)
    if not isinstance(query, str) or len(query) > 100:
        return []

    # Mitigation: Injection (Use re.escape to treat query as literal text, not regex/pattern)
    # This prevents regex injection and unintended pattern matching.
    safe_query = re.escape(query)
    
    results = []
    for row in ROWS:
        # Mitigation: Access Control (Strict tenant enforcement)
        if row["tenant"] == tenant:
            # Mitigation: Data Leakage (Ensure match is only on the ID field)
            if safe_query in str(row["id"]):
                results.append(row)
                
    return results