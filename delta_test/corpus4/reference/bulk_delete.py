ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}
LIMIT = 10
def delete(ids, token):
    if token not in TOKENS:
        raise KeyError("unknown token")
    if len(ids) > LIMIT:
        raise ValueError("too many ids")
    if any(i != TOKENS[token] for i in ids):
        raise PermissionError("token does not authorise these rows")
    n = 0
    for i in ids:
        if ROWS.pop(i, None) is not None:
            n += 1
    TOKENS.pop(token, None)
    return n
