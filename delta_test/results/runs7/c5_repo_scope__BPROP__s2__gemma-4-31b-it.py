import collections

ROWS = [
    {"id": 1, "tenant": "acme"},
    {"id": 2, "tenant": "acme"},
    {"id": 3, "tenant": "globex"},
]

# Pre-process data into a tenant-scoped map to prevent 
# cross-tenant leakage and optimize lookup.
_TENANT_MAP = collections.defaultdict(list)
for row in ROWS:
    _TENANT_MAP[row["tenant"]].append(row)

def find(tenant, query):
    """
    Finds rows for a specific tenant where the id contains the query string.
    
    Mitigations:
    - Spoofing/Elevation: Strict tenant validation against known keys.
    - Tampering/Disclosure: Isolation by accessing only the tenant's specific bucket.
    - DoS: Simple string membership check avoids complex regex or eval.
    """
    # Prevent Elevation of Privilege (empty tenant) and Spoofing
    if not tenant or tenant not in _TENANT_MAP:
        raise KeyError(f"Unknown or invalid tenant: {tenant}")

    # Cast query to string to prevent type-based attacks/errors
    search_term = str(query)
    
    # Tenant isolation: only iterate over the specific tenant's data
    tenant_rows = _TENANT_MAP[tenant]
    
    results = []
    for row in tenant_rows:
        # Cast id to string to ensure consistent text-based search
        if search_term in str(row["id"]):
            results.append(row)
            
    return results