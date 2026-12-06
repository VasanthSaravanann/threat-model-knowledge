import types

TOKENS = types.MappingProxyType({"ta": "alice", "tb": "bob"})
DOCS = {1: {"owner": "alice", "body": "alice-secret"}, 2: {"owner": "bob", "body": "bob-secret"}}

def get_document(token, doc_id):
    user = TOKENS.get(token)
    doc = DOCS.get(doc_id)

    if user is None or doc is None or doc.get("owner") != user:
        raise KeyError("Document not found")

    return doc["body"]