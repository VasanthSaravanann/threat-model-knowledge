import logging
import copy

# Configure logging for audit trail (Repudiation)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

# In a real scenario, this would be replaced by a secure session/token validation system (Spoofing/EoP)
AUTHORIZED_TENANTS = {"acme", "globex"}

def find(tenant, query):
    """
    Finds rows for a specific tenant where the ID contains the query string.
    """
    # Audit trail (Repudiation)
    logger.info(f"Query initiated - Tenant: {tenant}, Query: {query}")

    # Authorization check (Spoofing / Elevation of Privilege)
    if tenant not in AUTHORIZED_TENANTS:
        # Generic error to avoid leaking internal state (Information Disclosure)
        raise PermissionError("Access denied or invalid tenant.")

    # Type check to prevent DoS via complex object __str__ methods (Denial of Service)
    if not isinstance(query, str):
        raise TypeError("Query must be a string.")

    # Prevent full enumeration via empty string (Information Disclosure)
    if not query:
        return []

    results = []
    for row in ROWS:
        if row["tenant"] == tenant:
            # Convert ID to string for comparison
            if query in str(row["id"]):
                # Return a deep copy to prevent mutation of the original data (Tampering)
                results.append(copy.deepcopy(row))
    
    return results