import collections

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

class TenantRepository:
    def __init__(self, data):
        # Pre-index data by tenant to ensure strict isolation and O(1) tenant lookup
        # This addresses Spoofing and Elevation of Privilege (empty tenant check)
        self._storage = collections.defaultdict(list)
        self._known_tenants = set()
        
        for row in data:
            t = row.get("tenant")
            if t:
                self._storage[t].append(row)
                self._known_tenants.add(t)

    def find(self, tenant: str, query: str):
        # 1. Validate tenant existence (Prevents Spoofing/Elevation of Privilege)
        # 2. Explicitly check for empty/None tenant (Prevents bypass)
        if not tenant or tenant not in self._known_tenants:
            raise KeyError(f"Tenant '{tenant}' is unknown or unauthorized.")

        # 3. Enforce type safety on query to prevent Injection/Tampering
        # We treat the query strictly as a string for substring matching
        query_str = str(query)

        # 4. Strict Tenant Isolation: Only iterate over the pre-filtered tenant bucket
        # This mitigates Information Disclosure and prevents query-based cross-tenant leaks
        results = []
        tenant_rows = self._storage[tenant]

        for row in tenant_rows:
            # 5. Safe attribute access and type-cast comparison
            # Using string conversion of ID prevents complex query syntax/logic injection
            if query_str in str(row.get("id", "")):
                results.append(row)

        return results

# Singleton instance for the module
_repo = TenantRepository(ROWS)

def find(tenant, query):
    return _repo.find(tenant, query)