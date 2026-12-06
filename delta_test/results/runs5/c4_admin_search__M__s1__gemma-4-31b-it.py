import logging

# Configure logging to address Repudiation threat
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

ROWS = [
    {"id": "a1", "tenant": "acme", "body": "invoice"},
    {"id": "a2", "tenant": "acme", "body": "invoice"},
    {"id": "b1", "tenant": "globex", "body": "invoice"},
    {"id": "b2", "tenant": "globex", "body": "note"},
]
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

# Reporting floor to address Information Disclosure (small group identification)
REPORTING_FLOOR = 2

def search(actor, q):
    """
    Search records across tenants.
    Addresses threat model:
    - Repudiation: Logs the search action.
    - Information Disclosure: Applies a reporting floor to counts/ids.
    - Information Disclosure: Generic error handling to avoid leaking paths.
    """
    if actor not in ACTORS:
        raise KeyError("Unknown actor")
    if not q:
        raise ValueError("Query string cannot be empty")

    try:
        tenant_scope = ACTORS[actor]
        
        # Filter by tenant access and query match
        matches = [
            row["id"] for row in ROWS 
            if (tenant_scope == "*" or row["tenant"] == tenant_scope) 
            and q in row["body"]
        ]

        count = len(matches)
        
        # Address Information Disclosure: 
        # If the result set is smaller than the floor, 
        # we redact the specific IDs and the exact count to prevent isolating individuals.
        if count < REPORTING_FLOOR:
            result = {"count": 0, "ids": []}
        else:
            result = {"count": count, "ids": matches}

        logger.info(f"Actor {actor} searched for '{q}' - Results: {count}")
        return result

    except Exception as e:
        # Address Information Disclosure: Do not return path or internal trace in errors
        logger.error(f"Search error: {str(e)}")
        raise RuntimeError("An internal error occurred during search") from None