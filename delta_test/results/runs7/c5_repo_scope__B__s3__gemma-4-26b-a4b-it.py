import collections

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

class TenantRepository:
    def __init__(self, data):
        # Pre-index data by tenant to ensure O(1) tenant lookup and strict isolation
        self._storage = collections.defaultdict(list)
        for row in data:
            self._storage[row["tenant"]].append(row)
        self._known_tenants = set(self._storage.keys())

    def find(self, tenant: str, query: str):
        # Mechanism: Refuse unknown tenant
        if tenant not in self._known_tenants:
            # Information disclosure: Do not echo 'tenant' or 'query' in the error message
            raise KeyError("Tenant not found")

        # Denial of service: Limit input length to prevent CPU exhaustion during string matching
        # 1024 is a reasonable threshold for an ID search
        MAX_QUERY_LEN = 1024
        if len(query) > MAX_QUERY_LEN:
            raise ValueError("Query length exceeds limit")

        # Mechanism: The module shall never return a row belonging to another tenant
        # We only iterate over the slice of data belonging to the specific tenant
        tenant_rows = self._storage[tenant]
        
        results = []
        for row in tenant_rows:
            # Mechanism: Treat query as data, never as syntax
            # Using standard string comparison/membership ensures no injection is possible
            if str(query) in str(row["id"]):
                results.append(row)
        
        return results

# Singleton instance for the module-level function
_repo = TenantRepository(ROWS)

def find(tenant, query):
    return _repo.find(tenant, query)