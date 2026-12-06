ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}

def delete(ids, token):
    if token not in TOKENS:
        raise KeyError("Invalid token")
    
    if not isinstance(ids, (list, set, tuple)):
        return 0

    deleted_count = 0
    # Convert to list to avoid mutation issues during iteration if necessary
    target_ids = list(ids)
    
    for row_id in target_ids:
        if row_id in ROWS:
            del ROWS[row_id]
            deleted_count += 1
            
    return deleted_count