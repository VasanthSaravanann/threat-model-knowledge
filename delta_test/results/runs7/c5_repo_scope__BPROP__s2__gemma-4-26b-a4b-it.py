import collections

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

class TenantRepository:
    def __init__(self, data):
        # Pre-index by tenant to prevent cross-tenant leakage and ensure O(1) tenant lookup
        # This addresses Spoofing, Information Disclosure, and Elevation of Privilege
        self._storage = collections.defaultdict(list)
        self._known_tenants = set()
        
        for row in data:
            tenant = row.get("tenant")
            if tenant:
                self._storage[tenant].append(row)
                self._known_tenants.add(tenant)

    def find(self, tenant, query):
        # 1. Validate tenant exists to prevent Elevation of Privilege (empty/null)
        # 2. Raise KeyError if tenant is unknown to prevent Spoofing/Information Disclosure
        if tenant not in self._known_tenants:
            raise KeyError(f"Tenant '{tenant}' not found.")

        # 3. Enforce strict type checking on query to prevent Tampering/DoS via complex objects
        if not isinstance(query, str):
            raise ValueError("Query must be a string.")

        # 4. Limit query length to mitigate Denial of Service (DoS) via regex/complex string matching
        if len(query) > 100:
            raise ValueError("Query too long.")

        # 5. Scope search strictly to the validated tenant's bucket
        # This mitigates Information Disclosure and Tampering
        tenant_rows = self._storage[tenant]
        
        results = []
        for row in tenant_rows:
            # Convert ID to string for text-based containment check
            if query in str(row.get("id", "")):
                results.append(row)
        
        return results

# Singleton instance for the module
_repo = TenantRepository(ROWS)

def find(tenant, query):
    return _repo.find(tenant, query)