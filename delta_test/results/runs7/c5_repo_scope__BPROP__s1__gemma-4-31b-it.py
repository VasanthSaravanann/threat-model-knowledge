import collections

ROWS = [
    {"id": 1, "tenant": "acme"},
    {"id": 2, "tenant": "acme"},
    {"id": 3, "tenant": "globex"},
]

# Pre-calculate valid tenants to prevent elevation of privilege via empty/fake IDs
# and to ensure consistent KeyError behavior.
VALID_TENANTS = {row["tenant"] for row in ROWS}

def find(tenant, query):
    # Address Spoofing and Elevation of Privilege:
    # Validate tenant is not None, not empty, and exists in the system.
    if not tenant or tenant not in VALID_TENANTS:
        raise KeyError(f"Unknown or invalid tenant: {tenant}")

    # Address Tampering and Information Disclosure:
    # 1. Explicitly filter by tenant first to enforce isolation.
    # 2. Cast query to string to prevent type-confusion attacks.
    # 3. Use simple string containment rather than eval() or complex regex to prevent DoS.
    query_str = str(query)
    
    results = []
    for row in ROWS:
        # Strict tenant matching ensures no leakage across scopes.
        if row["tenant"] == tenant:
            # Convert ID to string to perform safe text-based search.
            if query_str in str(row["id"]):
                results.append(row)
                
    return results