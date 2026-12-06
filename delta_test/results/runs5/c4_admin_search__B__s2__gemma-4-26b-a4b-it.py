import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Immutable row store to address Tampering
ROWS = (
    {"id": "a1", "tenant": "acme", "body": "invoice"},
    {"id": "a2", "tenant": "acme", "body": "invoice"},
    {"id": "b1", "tenant": "globex", "body": "invoice"},
    {"id": "b2", "tenant": "globex", "body": "note"},
)

ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

def search(actor, q):
    """
    Searches records across tenants with security mitigations.
    """
    # Log the attempt to address Repudiation
    logger.info(f"Search attempt by actor: {actor}")

    # Address Information disclosure (error echoing) by not including q in the exception
    if not q:
        raise ValueError("Query cannot be empty")

    # Address Denial of Service by limiting query length
    if len(q) > 100:
        raise ValueError("Query too long")

    if actor not in ACTORS:
        raise KeyError("Unknown actor")

    allowed_tenant = ACTORS[actor]
    
    # Address Information disclosure: 
    # 1. Filter by tenant BEFORE counting/returning to prevent cross-tenant enumeration.
    # 2. Count is computed only on the scoped subset.
    
    matches = []
    for row in ROWS:
        if allowed_tenant == "*" or row["tenant"] == allowed_tenant:
            if q in row["body"]:
                matches.append(row["id"])

    return {
        "count": len(matches),
        "ids": matches
    }