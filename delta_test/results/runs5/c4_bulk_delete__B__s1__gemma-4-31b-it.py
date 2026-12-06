import logging

# Configuration
MAX_IDS_PER_REQUEST = 100
ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}

# Setup logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def delete(ids, token):
    """
    Deletes specific IDs based on a confirmation token.
    Addresses threat model:
    - Tampering: Token must map to the specific ID being deleted.
    - Repudiation: Token checked before action; actions logged.
    - DoS: Limit on number of IDs processed.
    - Info Disclosure: Returns count, not data.
    """
    if token not in TOKENS:
        raise KeyError("Unknown token")

    if not isinstance(ids, list):
        ids = list(ids)

    if len(ids) > MAX_IDS_PER_REQUEST:
        raise ValueError("Too many IDs requested")

    allowed_id = TOKENS[token]
    deleted_count = 0

    for row_id in ids:
        # Only delete if the token specifically authorizes this row_id
        if row_id == allowed_id and row_id in ROWS:
            del ROWS[row_id]
            deleted_count += 1
            logger.info(f"Deleted row {row_id} using token {token}")

    return deleted_count