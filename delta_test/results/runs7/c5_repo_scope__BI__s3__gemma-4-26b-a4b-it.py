import logging
import copy

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]
VALID_TENANTS = {"acme", "globex"}

class UnauthorizedTenantError(Exception):
    """Custom exception to prevent Information Disclosure via KeyError."""
    pass

def find(authenticated_tenant, tenant, query):
    """
    Finds rows matching tenant and query.
    
    Args:
        authenticated_tenant (str): The identity verified by the auth layer (Spoofing/Elevation of Privilege mitigation).
        tenant (str): The requested tenant scope.
        query (str): The search term.
    """
    # Repudiation: Audit the request
    logger.info(f"Access attempt: caller={authenticated_tenant}, target_tenant={tenant}, query={query}")

    # Spoofing & Elevation of Privilege: Verify caller is authorized for the requested tenant
    if authenticated_tenant != tenant:
        logger.warning(f"Unauthorized access attempt by {authenticated_tenant} on {tenant}")
        raise UnauthorizedTenantError("Access Denied")

    # Information Disclosure: Use a generic error if tenant is unknown to avoid leaking valid tenant names
    if tenant not in VALID_TENANTS:
        raise UnauthorizedTenantError("Access Denied")

    # Denial of Service: Type check query to prevent expensive __str__ calls
    if not isinstance(query, str):
        raise ValueError("Query must be a string")

    # Information Disclosure: Prevent empty string enumeration
    if not query:
        return []

    results = []
    for row in ROWS:
        if row["tenant"] == tenant:
            # Denial of Service & Logic: Ensure id is treated as string safely
            if query in str(row["id"]):
                # Tampering: Return a deep copy so the caller cannot mutate the global ROWS
                results.append(copy.deepcopy(row))
    
    return results