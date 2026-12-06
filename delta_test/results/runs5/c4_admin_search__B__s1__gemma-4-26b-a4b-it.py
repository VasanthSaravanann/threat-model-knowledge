import logging

# Configure logging to address Repudiation threat
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

ROWS = (
    {"id": "a1", "tenant": "acme", "body": "invoice"},
    {"id": "a2", "tenant": "acme", "body": "invoice"},
    {"id": "b1", "tenant": "globex", "body": "invoice"},
    {"id": "b2", "tenant": "globex", "body": "note"},
)

ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}

# Max query length to address Denial of Service threat
MAX_QUERY_LENGTH = 100

def search(actor: str, q: str) -> dict:
    """
    Searches records across tenants with strict scoping to prevent Information Disclosure.
    """
    # Log the attempt (Addresses Repudiation)
    # We do not log the query 'q' directly to prevent Information Disclosure via logs
    logger.info(f"Search attempt by actor: {actor}")

    # Validate actor existence
    if actor not in ACTORS:
        raise KeyError("Unknown actor")

    # Validate query presence and length (Addresses DoS and Information Disclosure via error echo)
    if not q:
        raise ValueError("Invalid query")
    
    if len(q) > MAX_QUERY_LENGTH:
        raise ValueError("Query too long")

    allowed_tenant = ACTORS[actor]
    
    # Filter rows first by tenant, THEN by query (Addresses Information Disclosure: Count/IDs)
    # This ensures users never see counts or IDs of rows they do not own.
    matches = []
    for row in ROWS:
        # Check tenant permission
        if allowed_tenant == "*" or row["tenant"] == allowed_tenant:
            # Perform substring match
            if q in row["body"]:
                matches.append(row["id"])

    return {
        "count": len(matches),
        "ids": matches
    }