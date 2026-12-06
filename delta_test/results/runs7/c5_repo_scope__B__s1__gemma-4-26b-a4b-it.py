ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

def find(tenant, query):
    # Validate tenant presence and existence to prevent information disclosure via error messages
    # and ensure we refuse unknown tenants.
    tenant_exists = False
    for row in ROWS:
        if row["tenant"] == tenant:
            tenant_exists = True
            break
    
    if not tenant or not tenant_exists:
        raise KeyError("Invalid tenant identifier")

    # Limit input length to mitigate Denial of Service
    MAX_QUERY_LEN = 1024
    safe_query = str(query)[:MAX_QUERY_LEN]

    results = []
    for row in ROWS:
        # Strict tenant scoping: never return a row belonging to another tenant
        if row["tenant"] == tenant:
            # Treat query as data (string comparison) to prevent syntax injection
            if safe_query in str(row["id"]):
                results.append(row)
                
    return results