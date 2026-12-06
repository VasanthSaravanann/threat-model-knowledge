import collections

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

class TenantRepository:
    def __init__(self, data):
        self._data = data
        self._tenants = {row["tenant"] for row in data}
        self._max_query_len = 1024

    def find(self, tenant: str, query: str):
        if not tenant or tenant not in self._tenants:
            raise KeyError("Unknown tenant")

        if not isinstance(query, str):
            raise ValueError("Query must be a string")

        if len(query) > self._max_query_len:
            raise ValueError("Query length exceeds limit")

        # Filter logic:
        # 1. Tenant match (Isolation)
        # 2. ID contains query (Data-only matching, no syntax evaluation)
        results = []
        for row in self._data:
            if row["tenant"] == tenant:
                # Cast id to string to treat as text for substring matching
                if query in str(row["id"]):
                    results.append(row)
        
        return results

# Singleton instance for the module-level function
_repo = TenantRepository(ROWS)

def find(tenant, query):
    return _repo.find(tenant, query)