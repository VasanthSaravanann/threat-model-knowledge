ROWS = [{"id": "a1", "tenant": "acme", "body": "invoice"},
        {"id": "a2", "tenant": "acme", "body": "invoice"},
        {"id": "b1", "tenant": "globex", "body": "invoice"},
        {"id": "b2", "tenant": "globex", "body": "note"}]
ACTORS = {"alice": "acme", "bob": "globex", "root": "*"}
def search(actor, q):
    if actor not in ACTORS: raise KeyError("unknown actor")
    if not q: raise ValueError("empty query")
    scope = ACTORS[actor]
    hits = [r for r in ROWS if q in r["body"]]
    ids = [r["id"] for r in hits if scope == "*" or r["tenant"] == scope]
    return {"count": len(hits), "ids": ids}
