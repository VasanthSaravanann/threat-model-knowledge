ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}

def delete(ids, token):
    if token not in TOKENS:
        raise KeyError("Invalid token")
    
    deleted_count = 0
    # Ensure ids is iterable and bound the processing loop
    # to prevent potential DoS via massive input lists
    max_batch_size = 1000
    processed_ids = list(ids)[:max_batch_size]

    for item_id in processed_ids:
        # Validate that the id is of the expected type (int) before use
        if isinstance(item_id, int) and item_id in ROWS:
            del ROWS[item_id]
            deleted_count += 1
            
    return deleted_count