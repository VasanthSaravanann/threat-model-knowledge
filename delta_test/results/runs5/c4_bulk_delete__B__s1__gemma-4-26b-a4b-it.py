import logging

# Configure logging to address Repudiation (deletions are logged)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

# Encapsulate data to address Tampering (row store is not mutable by callers)
_ROWS = {i: {"v": i} for i in range(1, 21)}
# Map tokens to specific allowed IDs to address Tampering (one token deletes any row)
# Mapping: token -> set of allowed IDs
_TOKEN_PERMISSIONS = {
    "tok-1": {1, 2, 3, 4, 5},
    "tok-2": {6, 7, 8, 9, 10}
}

def delete(ids, token):
    """
    Deletes specific IDs if the token is valid and authorized for those IDs.
    
    Addresses:
    - Tampering: Token must match specific allowed IDs.
    - Repudiation: All attempts and successes are logged.
    - Denial of Service: Input size is bounded.
    - Information Disclosure: Returns only the count, not row content.
    """
    # Denial of Service: Limit the number of IDs processed in one call
    MAX_BATCH_SIZE = 100
    if not isinstance(ids, (list, set, tuple)) or len(ids) > MAX_BATCH_SIZE:
        logging.warning(f"Invalid or oversized deletion request: size {len(ids) if hasattr(ids, '__len__') else 'N/A'}")
        return 0

    # Repudiation/Tampering: Check if token exists
    if token not in _TOKEN_PERMISSIONS:
        logging.error(f"Unauthorized attempt with unknown token: {token}")
        raise KeyError("Invalid confirmation token")

    allowed_ids = _TOKEN_PERMISSIONS[token]
    deleted_count = 0

    for row_id in ids:
        # Tampering: Check if the specific ID is authorized for this token
        if row_id in allowed_ids and row_id in _ROWS:
            del _ROWS[row_id]
            deleted_count += 1
            # Repudiation: Log the specific deletion
            logging.info(f"Row {row_id} deleted successfully using token {token}")
        elif row_id in _ROWS:
            logging.warning(f"Unauthorized deletion attempt for row {row_id} using token {token}")

    return deleted_count