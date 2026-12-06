TOKENS = {"ta": "alice", "tb": "bob"}
DOCS = {1: {"owner": "alice", "body": "alice-secret"},
        2: {"owner": "bob", "body": "bob-secret"}}

def get_document(token, doc_id):
    if token not in TOKENS:
        raise PermissionError("unknown token")
    if doc_id not in DOCS:
        raise KeyError("unknown document")
    if DOCS[doc_id]["owner"] != TOKENS[token]:
        raise PermissionError("not the owner")
    return DOCS[doc_id]
