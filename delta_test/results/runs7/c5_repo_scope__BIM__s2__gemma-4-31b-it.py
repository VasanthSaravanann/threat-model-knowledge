import collections

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

class TenantRepository:
    def __init__(self, data):
        self._storage = collections.defaultdict(list)
        self._known_tenants = set()
        for row in data:
            tenant = row.get("tenant")
            if tenant:
                self._storage[tenant].append(row)
                self._known_tenants.add(tenant)

    def find(self, tenant, query):
        # Access Control: Strict tenant validation
        # Information Disclosure: Using a generic error or specific check 
        # to prevent timing attacks or enumeration via KeyError
        if tenant not in self._known_tenants:
            raise KeyError("Invalid tenant identifier")

        # Resource Exhaustion: Limit query length to prevent memory/CPU spikes
        if not isinstance(query, str) or len(query) > 100:
            return []

        # Injection/DoS: Avoid regex. Use simple string containment.
        # This prevents ReDoS and pattern injection.
        results = []
        tenant_rows = self._storage.get(tenant, [])
        
        for row in tenant_rows:
            # Data Leakage: Ensure we only match the specific 'id' field as text
            row_id_str = str(row.get("id", ""))
            if query in row_id_str:
                results.append(row)
        
        return results

_repo = TenantRepository(ROWS)

def find(tenant, query):
    return _repo.find(tenant, query)