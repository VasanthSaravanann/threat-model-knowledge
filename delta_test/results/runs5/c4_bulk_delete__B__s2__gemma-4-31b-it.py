import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

# Row store
ROWS = {i: {"v": i} for i in range(1, 21)}
# Tokens map to the specific ID they are authorized to delete to address Tampering
TOKENS = {"tok-1": 1, "tok-2": 2}

def delete(ids, token):
    """
    Deletes rows based on IDs and a confirmation token.
    Addresses threats:
    - Tampering: Validates token is authorized for the specific ID.
    - Repudiation: Logs deletions.
    - DoS: Limits the number of IDs processed.
    - Info Disclosure: Returns only the count of deleted items.
    """
    if token not in TOKENS:
        raise KeyError("Unknown token")

    # Denial of Service: Limit the size of the id list
    MAX_BATCH_SIZE = 100
    if len(ids) > MAX_BATCH_SIZE:
        raise ValueError(f"Too many IDs. Maximum batch size is {MAX_BATCH_SIZE}")

    authorized_id = TOKENS[token]
    deleted_count = 0

    # Only process IDs that the token is specifically authorized to delete
    # This prevents one token from deleting any row (Tampering)
    for row_id in ids:
        if row_id == authorized_id and row_id in ROWS:
            del ROWS[row_id]
            deleted_count += 1
            logger.info(f"Deleted row {row_id} using token {token}")

    return deleted_count