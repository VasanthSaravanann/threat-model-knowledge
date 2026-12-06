import logging
import copy

# Configure logging for Repudiation threat mitigation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

ROWS = [{"id": 1, "tenant": "acme"}, {"id": 2, "tenant": "acme"}, {"id": 3, "tenant": "globex"}]

# Mock Access Control List for Spoofing/Elevation of Privilege mitigation
# In a real system, this would be linked to an authenticated session/JWT
AUTHORIZED_TENANTS = {"acme", "globex"}

def find(authenticated_tenant, requested_tenant, query):
    """
    Finds rows for a specific tenant.
    
    :param authenticated_tenant: The identity verified via auth mechanism (Mitigates Spoofing/EoP)
    :param requested_tenant: The tenant the user is attempting to access
    :param query: The search string
    """
    # Repudiation: Audit the access attempt
    logger.info(f"Access attempt: user={authenticated_tenant}, target_tenant={requested_tenant}, query={query}")

    # Spoofing & Elevation of Privilege: Verify caller is authorized for the requested tenant
    if authenticated_tenant != requested_tenant or requested_tenant not in AUTHORIZED_TENANTS:
        # Information Disclosure: Use a generic error to avoid leaking valid tenant names
        raise PermissionError("Access Denied")

    # Denial of Service: Ensure query is a string to prevent expensive __str__ calls on complex objects
    if not isinstance(query, str):
        raise ValueError("Query must be a string")

    # Information Disclosure: Prevent full enumeration via empty string
    if not query:
        raise ValueError("Query cannot be empty")

    # Information Disclosure: Check if tenant exists in data without leaking existence via KeyError
    tenant_exists = any(row["tenant"] == requested_tenant for row in ROWS)
    if not tenant_exists:
        raise PermissionError("Access Denied")

    results = []
    for row in ROWS:
        if row["tenant"] == requested_tenant:
            # Convert ID to string for text matching
            if query in str(row["id"]):
                # Tampering: Return a deep copy to prevent mutation of the source ROWS
                results.append(copy.deepcopy(row))

    return results