import collections

ROWS = [
    {"id": 1, "tenant": "acme"},
    {"id": 2, "tenant": "acme"},
    {"id": 3, "tenant": "globex"},
]

# Pre-index data to enforce strict tenant isolation and prevent 
# full table scans (DoS) or cross-tenant leaks.
_TENANT_MAP = collections.defaultdict(list)
for row in ROWS:
    _TENANT_MAP[row["tenant"]].append(row)

def find(tenant, query):
    """
    Finds rows for a specific tenant where the id contains the query string.
    """
    # Mitigation: Elevation of Privilege / Spoofing
    # Ensure tenant is a non-empty string to prevent bypasses via None or empty values.
    if not isinstance(tenant, str) or not tenant.strip():
        raise KeyError("Invalid or missing tenant identifier")

    # Mitigation: Information Disclosure / Spoofing
    # Strict lookup in the pre-indexed map. If tenant doesn't exist, raise KeyError.
    if tenant not in _TENANT_MAP:
        raise KeyError(f"Tenant '{tenant}' is unknown")

    # Mitigation: Tampering / Information Disclosure
    # We operate only on the subset of data belonging to the verified tenant.
    # We treat the query as a literal string to prevent injection/syntax attacks.
    tenant_rows = _TENANT_MAP[tenant]
    
    # Mitigation: Denial of Service
    # We use a simple string containment check on a limited subset of data.
    query_str = str(query)
    
    results = [
        row for row in tenant_rows 
        if query_str in str(row["id"])
    ]
    
    return results