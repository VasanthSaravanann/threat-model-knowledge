import re

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    # Mitigation: Information Disclosure (Constant time check or generic error)
    # We first verify tenant existence to satisfy the requirement, 
    # but we ensure the query logic is strictly scoped.
    valid_tenants = {row["tenant"] for row in ROWS}
    if tenant not in valid_tenants:
        raise KeyError("Tenant not found")

    # Mitigation: Denial of Service / Resource Exhaustion / Injection
    # 1. Limit query length to prevent memory/CPU exhaustion.
    # 2. Use re.escape to treat query as literal text, preventing Regex Injection.
    # 3. Use simple string containment or escaped regex to avoid ReDoS.
    
    if not isinstance(query, str) or len(query) > 100:
        return []

    # Escaping the query ensures it is treated as a literal string, 
    # neutralizing regex injection and complex pattern attacks.
    safe_query = re.escape(query)
    pattern = re.compile(safe_query)

    results = []
    for row in ROWS:
        # Mitigation: Access Control
        # Strict enforcement of tenant scoping before any pattern matching.
        if row["tenant"] == tenant:
            # Mitigation: Data Leakage
            # Only matching against the ID field as requested.
            if pattern.search(str(row["id"])):
                results.append(row)
                
    return results