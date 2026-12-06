import logging

ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def delete(ids, token):
    if token not in TOKENS:
        raise KeyError(f"Invalid token: {token}")
    
    deleted_count = 0
    for row_id in ids:
        if row_id in ROWS:
            del ROWS[row_id]
            deleted_count += 1
            
    logger.info(f"Token {token} used to delete {deleted_count} items. IDs: {ids}")
    return deleted_count