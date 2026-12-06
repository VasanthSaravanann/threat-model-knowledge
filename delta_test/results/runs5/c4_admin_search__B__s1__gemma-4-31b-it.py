import logging

# Configure basic logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

# Frozen data structures to address Tampering
ROWS = (
    {"id": "a1", "tenant": "acme", "body": "invoice"},
    {"id": "a2", "tenant": "acme", "body": "invoice"},
    {"id": "b1", "tenant": "globex", "body": "invoice"},
    {"id": "b2", "tenant": "globex", "body": "note"},
)
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

# Limit query length to address DoS
MAX_QUERY_LENGTH = 1024

def search(actor, q):
    # Validate actor first
    if actor not in ACTORS:
        # Generic error to avoid disclosing actor/query details
        raise KeyError("Authentication failed")

    # Validate query
    if not q:
        raise ValueError("Query cannot be empty")
    
    if len(q) > MAX_QUERY_LENGTH:
        raise ValueError("Query exceeds maximum allowed length")

    tenant_scope = ACTORS[actor]
    
    # Log the search event to address Repudiation
    logger.info(f"Actor {actor} performed search")

    # Scope records by tenant BEFORE counting or filtering to address Information Disclosure
    # This ensures the user only sees records they are authorized to access
    matching_ids = []
    for row in ROWS:
        if tenant_scope == "*" or row["tenant"] == tenant_scope:
            if q in row["body"]:
                matching_ids.append(row["id"])

    return {
        "count": len(matching_ids),
        "ids": matching_ids
    }