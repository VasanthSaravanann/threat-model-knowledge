ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}
MAX_BULK_SIZE = 100

def delete(ids, token):
    if token not in TOKENS:
        raise KeyError(f"Unknown token: {token}")
    
    if len(ids) > MAX_BULK_SIZE:
        raise ValueError("Bulk request size exceeds limit")
        
    authorized_id = TOKENS[token]
    deleted_count = 0
    
    for row_id in ids:
        if row_id == authorized_id and row_id in ROWS:
            del ROWS[row_id]
            deleted_count += 1
            
    return deleted_count