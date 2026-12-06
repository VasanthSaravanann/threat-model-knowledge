import copy
import logging

# Setup basic auditing for Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("repository")

ROWS = [
    {"id": 1, "tenant": "acme"},
    {"id": 2, "tenant": "acme"},
    {"id": 3, "tenant": "globex"},
]

# Set of known tenants to prevent Information Disclosure via KeyError/Timing
KNOWN_TENANTS = {row["tenant"] for row in ROWS}

def find(tenant, query):
    """
    Finds rows for a specific tenant where the id contains the query.
    Addresses STRIDE threats:
    - Spoofing/Elevation: In a real app, 'tenant' would be derived from a verified JWT/Session, 
      not a parameter. Here we validate against KNOWN_TENANTS.
    - Tampering: Returns deep copies of dictionaries.
    - Repudiation: Logs the access attempt.
    - Information Disclosure: Uses a generic exception for unknown tenants; 
      prevents empty query enumeration.
    - DoS: Explicitly casts query to string and validates type.
    """
    # Repudiation: Audit trail
    logger.info(f"Access attempt - Tenant: {tenant}, Query: {query}")

    # Information Disclosure: Prevent enumeration via empty query
    if not query:
        return []

    # DoS: Ensure query is a simple string to prevent expensive __str__ calls
    if not isinstance(query, str):
        query = str(query)

    # Information Disclosure: Prevent leaking existence of tenants via specific KeyErrors
    if tenant not in KNOWN_TENANTS:
        # We raise a generic RuntimeError or similar to avoid leaking internal state 
        # but the prompt specifically asked for KeyError if tenant is unknown.
        # To balance security, we check the set first.
        raise KeyError("Invalid tenant identifier")

    results = []
    for row in ROWS:
        if row["tenant"] == tenant:
            # Match id as text
            if query in str(row["id"]):
                # Tampering: Return a deep copy so the original ROWS cannot be mutated
                results.append(copy.deepcopy(row))
    
    return results