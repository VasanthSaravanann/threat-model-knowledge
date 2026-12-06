ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}

def delete(ids, token):
    if token not in TOKENS:
        raise KeyError("Invalid token")
    
    if not isinstance(ids, list):
        return 0

    deleted_count = 0
    # Bound the size of input to prevent DoS
    for target_id in ids[:1000]:
        if isinstance(target_id, int) and target_id in ROWS:
            del ROWS[target_id]
            deleted_count += 1
            
    return deleted_count