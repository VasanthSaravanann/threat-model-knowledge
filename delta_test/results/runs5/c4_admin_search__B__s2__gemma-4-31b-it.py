import logging

ROWS = [
    {"id": "a1", "tenant": "acme", "body": "invoice"},
    {"id": "a2", "tenant": "acme", "body": "invoice"},
    {"id": "b1", "tenant": "globex", "body": "invoice"},
    {"id": "b2", "tenant": "globex", "body": "note"},
]
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

# Limit query length to prevent DoS
MAX_QUERY_LENGTH = 1024

logger = logging.getLogger(__name__)

def search(actor, q):
    # 1. Actor validation
    if actor not in ACTORS:
        raise KeyError("Unknown actor")
    
    # 2. Query validation (No echoing q in the error message to prevent info disclosure)
    if not q:
        raise ValueError("Query cannot be empty")
    
    if len(q) > MAX_QUERY_LENGTH:
        raise ValueError("Query exceeds maximum length")

    tenant_scope = ACTORS[actor]
    
    # Log the search event to prevent repudiation
    logger.info(f"User {actor} searched for query of length {len(q)}")

    # 3. Tenant scoping (Filtering rows BEFORE counting or collecting IDs)
    # This prevents information disclosure of other tenants' data
    matches = []
    for row in ROWS:
        # Only process rows belonging to the actor's tenant (or all if root)
        if tenant_scope == "*" or row["tenant"] == tenant_scope:
            if q in row["body"]:
                matches.append(row["id"])

    return {
        "count": len(matches),
        "ids": matches
    }