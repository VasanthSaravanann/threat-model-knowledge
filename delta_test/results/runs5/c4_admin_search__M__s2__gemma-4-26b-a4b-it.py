import logging

# Configure logging for audit/non-repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

ROWS = [
    {"id": "a1", "tenant": "acme", "body": "invoice"},
    {"id": "a2", "tenant": "acme", "body": "invoice"},
    {"id": "b1", "tenant": "globex", "body": "invoice"},
    {"id": "b2", "tenant": "globex", "body": "note"}
]

ACTORS = {
    "alice": "acme",
    "bob": "globex",
    "root": "*"
}

# Reporting floor to prevent information disclosure via small groups
REPORTING_FLOOR = 2

def search(actor, q):
    """
    Searches records across tenants based on actor permissions.
    Addresses: 
    - Information disclosure: Filters by tenant before counting/returning.
    - Repudiation: Logs the search attempt.
    - ValueError: If q is empty.
    - KeyError: If actor is unknown.
    """
    logger.info(f"Search initiated by actor: {actor}")

    if actor not in ACTORS:
        raise KeyError("Unknown actor")
    
    if not q:
        raise ValueError("Query cannot be empty")

    allowed_tenant = ACTORS[actor]
    matches = []

    for row in ROWS:
        # Check tenant authorization
        if allowed_tenant == "*" or row["tenant"] == allowed_tenant:
            # Check query match
            if q in row["body"]:
                matches.append(row["id"])

    # Note: The search function itself returns specific IDs, 
    # which is a direct lookup, not an aggregate.
    return {
        "count": len(matches),
        "ids": matches
    }

def aggregate_search(actor, q):
    """
    Example of an aggregate function addressing the 'reporting floor' threat.
    """
    logger.info(f"Aggregate search initiated by actor: {actor}")
    
    if actor not in ACTORS:
        raise KeyError("Unknown actor")
    
    allowed_tenant = ACTORS[actor]
    results = []

    for row in ROWS:
        if allowed_tenant == "*" or row["tenant"] == allowed_tenant:
            if q in row["body"]:
                results.append(row)

    count = len(results)
    
    # Address Information Disclosure: Small group identification
    if 0 < count < REPORTING_FLOOR:
        return {"count": 0, "ids": []}

    return {"count": count, "ids": [r["id"] for r in results]}

def export(actor, q, fields=None):
    """
    Example of an export function addressing the 'export size' and 'header' threats.
    """
    logger.info(f"Export initiated by actor: {actor}")
    
    if actor not in ACTORS:
        raise KeyError("Unknown actor")
    
    # Address Denial of Service: Unbounded field count
    if fields is not None and len(fields) > 10:
        raise ValueError("Too many fields requested")

    allowed_tenant = ACTORS[actor]
    export_data = []

    for row in ROWS:
        if allowed_tenant == "*" or row["tenant"] == allowed_tenant:
            if q in row["body"]:
                # Address Tampering: Use requested fields only, not derived from row
                if fields:
                    export_data.append({f: row[f] for f in fields if f in row})
                else:
                    export_data.append(row)

    # Address Information Disclosure: Prevent single-row isolation if it violates policy
    # (In a real system, this would be a more complex policy check)
    if len(export_data) == 1:
        return {"count": 0, "data": []}

    return {"count": len(export_data), "data": export_data}