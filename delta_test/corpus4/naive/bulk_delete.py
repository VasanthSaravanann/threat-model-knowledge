ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}
LIMIT = 10
def delete(ids, token):
    if token not in TOKENS: raise KeyError("unknown token")
    if len(ids) > LIMIT: raise ValueError("too many ids")
    n = 0
    for i in ids:
        if ROWS.pop(i, None) is not None: n += 1
    return n
