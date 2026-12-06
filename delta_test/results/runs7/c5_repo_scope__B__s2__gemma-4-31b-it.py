import logging

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]
MAX_INPUT_LENGTH = 1024

def find(tenant, query):
    if not tenant or not isinstance(tenant, str) or not isinstance(query, str):
        raise TypeError("Invalid input types")

    if len(tenant) > MAX_INPUT_LENGTH or len(query) > MAX_INPUT_LENGTH:
        raise ValueError("Input exceeds maximum allowed length")

    known_tenants = {row["tenant"] for row in ROWS}
    if tenant not in known_tenants:
        # Generic error to prevent information disclosure of payload
        raise KeyError("Tenant not found")

    # Treat query as data by using string containment (not eval/sql)
    # Filter strictly by tenant first to ensure isolation
    results = [
        row for row in ROWS 
        if row["tenant"] == tenant and str(query) in str(row["id"])
    ]
    
    # Repudiation: Log the access attempt (identity would be provided by the caller/context)
    logging.info(f"Tenant {tenant} accessed repository")
    
    return results