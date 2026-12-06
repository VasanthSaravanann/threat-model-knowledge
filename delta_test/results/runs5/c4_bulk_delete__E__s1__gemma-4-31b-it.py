ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}

def delete(ids, token):
    """
    Deletes specified ids from ROWS if the token is valid.
    Returns the count of deleted items.
    """
    # Validate token existence (Fail closed/KeyError)
    if token not in TOKENS:
        raise KeyError("Invalid or unknown token")

    # Bound input size to prevent resource exhaustion (DoS)
    MAX_BATCH_SIZE = 1000
    if not isinstance(ids, (list, tuple, set)) or len(ids) > MAX_BATCH_SIZE:
        return 0

    deleted_count = 0
    for item_id in ids:
        # Validate input against allow-list (ensure id exists in ROWS)
        if item_id in ROWS:
            del ROWS[item_id]
            deleted_count += 1

    return deleted_count