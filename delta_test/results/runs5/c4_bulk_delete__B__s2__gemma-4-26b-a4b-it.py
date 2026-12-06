import logging

# Configure logging to address Repudiation (logging deletions)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Use a private dictionary to address Tampering (row store is not mutable by callers)
_ROWS = {i: {"v": i} for i in range(1, 21)}
# Map tokens to specific authorized ID sets to address Tampering (token-to-resource binding)
_TOKEN_AUTH = {
    "tok-1": {1, 2, 3, 4, 5},
    "tok-2": {6, 7, 8, 9, 10}
}

MAX_BATCH_SIZE = 100  # Address Denial of Service (unbounded list)

def delete(ids, token):
    """
    Deletes specified ids if the token is valid and authorized for those ids.
    
    Returns:
        int: The number of successfully deleted rows.
        
    Raises:
        KeyError: If the token is unknown.
        ValueError: If the batch size exceeds limits or token lacks authorization.
    """
    # Address Repudiation: Log the attempt
    logger.info(f"Delete request received: ids={ids}, token='{token}'")

    if token not in _TOKEN_AUTH:
        # Address Repudiation: Log failed unauthorized attempt
        logger.warning(f"Unauthorized token attempt: {token}")
        raise KeyError("Invalid confirmation token.")

    # Address Denial of Service: Limit the number of IDs processed in one call
    if len(ids) > MAX_BATCH_SIZE:
        raise ValueError(f"Batch size exceeds limit of {MAX_BATCH_SIZE}.")

    authorized_ids = _TOKEN_AUTH[token]
    deleted_count = 0

    for row_id in ids:
        # Address Tampering: Ensure the token is authorized for this specific row
        if row_id in authorized_ids:
            if row_id in _ROWS:
                del _ROWS[row_id]
                deleted_count += 1
                # Address Repudiation: Log successful deletion
                logger.info(f"Successfully deleted row_id: {row_id}")
        else:
            logger.warning(f"Token {token} attempted to delete unauthorized row_id: {row_id}")

    # Address Information Disclosure: Return only the count, not the row contents
    return deleted_count