ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}

def delete(ids, token):
    if token not in TOKENS:
        raise KeyError(f"Unknown token: {token}")
    
    deleted_count = 0
    for item_id in ids:
        if item_id in ROWS:
            del ROWS[item_id]
            deleted_count += 1
            
    return deleted_count