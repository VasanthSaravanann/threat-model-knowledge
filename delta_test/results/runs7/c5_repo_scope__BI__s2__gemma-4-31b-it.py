import copy
import logging

# Configure basic logging for audit trails (Repudiation)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

ROWS = [
    {"id": 1, "tenant": "acme"},
    {"id": 2, "tenant": "acme"},
    {"id": 3, "tenant": "globex"}
]

# Set of valid tenants to prevent arbitrary spoofing/enumeration (Spoofing/Information Disclosure)
VALID_TENANTS = {row["tenant"] for row in ROWS}

def find(tenant, query):
    """
    Finds rows for a specific tenant where the ID contains the query string.
    Addresses STRIDE threats identified in the threat model.
    """
    # 1. Authentication/Authorization Simulation
    # In a real app, 'tenant' would be derived from a secure session/JWT, not a parameter.
    # Here we validate against a known set to prevent arbitrary tenant spoofing.
    if tenant not in VALID_TENANTS:
        logger.warning(f"Unauthorized or unknown tenant access attempt: {tenant}")
        # Use a generic error to avoid leaking internal structure via KeyError (Information Disclosure)
        raise PermissionError("Access denied.")

    # 2. Input Validation and Type Checking (DoS/Information Disclosure)
    if not isinstance(query, str):
        logger.error(f"Invalid query type provided by tenant {tenant}: {type(query)}")
        raise TypeError("Query must be a string.")

    if query == "":
        logger.warning(f"Empty query attempt by tenant {tenant} - blocked to prevent enumeration.")
        return []

    # 3. Audit Logging (Repudiation)
    logger.info(f"Tenant {tenant} queried for ID containing: {query}")

    results = []
    for row in ROWS:
        if row["tenant"] == tenant:
            # Convert ID to string safely for comparison
            if query in str(row["id"]):
                # 4. Defensive Copying (Tampering)
                # Return a deep copy to prevent mutation of the global ROWS state.
                results.append(copy.deepcopy(row))

    return results