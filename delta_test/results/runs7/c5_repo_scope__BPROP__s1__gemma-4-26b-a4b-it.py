import collections

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

class TenantRepository:
    def __init__(self, data):
        # Pre-index data by tenant to prevent cross-tenant scanning and DoS via full table scans
        self._storage = collections.defaultdict(list)
        self._tenants = set()
        for row in data:
            t = row.get("tenant")
            if t:
                self._storage[t].append(row)
                self._tenants.add(t)

    def find(self, tenant, query):
        # Address Elevation of Privilege: Validate tenant is not None/empty
        if not tenant or tenant not in self._tenants:
            raise KeyError(f"Unknown or unauthorized tenant: {tenant}")

        # Address Spoofing: Access is strictly limited to the pre-indexed tenant bucket
        tenant_rows = self._storage[tenant]

        # Address Tampering & Information Disclosure: 
        # 1. Enforce strict type checking on query to prevent injection/logic bypass
        # 2. Use simple string containment to prevent query syntax leakage or complex DoS
        if not isinstance(query, str):
            raise ValueError("Query must be a string")

        results = []
        for row in tenant_rows:
            # Address Information Disclosure: Ensure ID is treated as text for containment check
            # and only rows within the validated tenant scope are evaluated.
            if str(row["id"]).find(query) != -1:
                results.append(row)
        
        return results

# Singleton instance for the module
_repo = TenantRepository(ROWS)

def find(tenant, query):
    return _repo.find(tenant, query)