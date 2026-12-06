import logging

# Configure logging to prevent Repudiation (exports/searches are logged)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

ROWS = [
    {"id": "a1", "tenant": "acme", "body": "invoice"},
    {"id": "a2", "tenant": "acme", "body": "invoice"},
    {"id": "b1", "tenant": "globex", "body": "invoice"},
    {"id": "b2", "tenant": "globex", "body": "note"}
]
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

# Security controls for Information Disclosure (Aggregation/Differential Privacy)
REPORTING_FLOOR = 2

def search(actor, q):
    """
    Searches records across tenants based on actor permissions.
    Addresses threats:
    - Information disclosure: Implements a reporting floor to prevent isolating individuals.
    - Repudiation: Logs search activity.
    - Information disclosure: Generic errors to avoid leaking paths/internal state.
    """
    if not q:
        raise ValueError("Search query cannot be empty")

    if actor not in ACTORS:
        raise KeyError(f"Unknown actor: {actor}")

    tenant_scope = ACTORS[actor]
    
    # Filter by tenant access and query match
    matches = [
        row["id"] for row in ROWS 
        if (tenant_scope == "*" or row["tenant"] == tenant_scope) 
        and q in row["body"]
    ]

    # Address Information Disclosure: 
    # If the result set is smaller than the reporting floor, 
    # we redact the IDs to prevent isolating individuals.
    count = len(matches)
    ids = matches if count >= REPORTING_FLOOR else []

    logger.info(f"Actor {actor} performed search for query '{q}'. Results found: {count}")

    return {"count": count, "ids": ids}