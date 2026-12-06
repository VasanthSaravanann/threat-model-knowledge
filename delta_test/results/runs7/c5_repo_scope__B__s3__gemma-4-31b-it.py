import logging

# Configuration
ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]
MAX_INPUT_LENGTH = 1024

# Setup basic logging for repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

def find(tenant, query):
    """
    Finds rows for a specific tenant where the ID contains the query string.
    """
    # Denial of Service: Prevent unbounded input lengths
    if not isinstance(tenant, str) or len(tenant) > MAX_INPUT_LENGTH:
        raise ValueError("Invalid tenant input")
    if not isinstance(query, str) or len(query) > MAX_INPUT_LENGTH:
        raise ValueError("Invalid query input")

    # Mechanism: Refuse empty or unknown tenant
    if not tenant:
        raise KeyError("Tenant identifier cannot be empty")

    # Verify tenant existence before processing
    known_tenants = {row["tenant"] for row in ROWS}
    if tenant not in known_tenants:
        # Information disclosure: Generic error message, no payload echo
        raise KeyError("Tenant not found")

    # Repudiation: Record the operation
    logger.info(f"Tenant {tenant} performed a find operation")

    # Mechanism: Ensure no rows from other tenants are returned
    # Mechanism: Query treated as data (string containment check, not eval/sql)
    results = [
        row for row in ROWS 
        if row["tenant"] == tenant and query in str(row["id"])
    ]
    
    return results