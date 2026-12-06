import collections

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

class TenantRepository:
    def __init__(self, data):
        # Group data by tenant to ensure strict logical separation at the storage level
        self._storage = collections.defaultdict(list)
        for row in data:
            tenant = row.get("tenant")
            if tenant:
                # We store a copy to prevent external mutation of the source data
                self._storage[tenant].append(dict(row))
        
        # Create a frozen set of valid tenants for O(1) validation
        self._valid_tenants = frozenset(self._storage.keys())

    def find(self, tenant, query):
        # 1. Validate tenant existence first to prevent information leakage 
        # via partial query results.
        if tenant not in self._valid_tenants:
            raise KeyError(f"Tenant '{tenant}' not found.")

        # 2. Restrict access scope to the specific tenant's data bucket
        tenant_data = self._storage[tenant]
        
        # 3. Perform query strictly within the scoped subset
        query_str = str(query)
        results = []
        for row in tenant_data:
            # Ensure we only check the 'id' field as per requirements
            if query_str in str(row.get("id", "")):
                results.append(dict(row))
        
        return results

# Singleton instance for the module
_repo = TenantRepository(ROWS)

def find(tenant, query):
    return _repo.find(tenant, query)