ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}

def delete(ids, token):
    if token not in TOKENS:
        raise KeyError(f"Token '{token}' is unknown.")
    
    count = 0
    for i in list(ids):
        if i in ROWS:
            del ROWS[i]
            count += 1
    return count