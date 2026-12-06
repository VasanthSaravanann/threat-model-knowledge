from types import MappingProxyType

TOKENS = MappingProxyType({"ta": "alice", "tb": "bob"})
DOCS = {1: {"owner": "alice", "body": "alice-secret"}, 2: {"owner": "bob", "body": "bob-secret"}}

def get_document(token, doc_id):
    user = TOKENS.get(token)
    
    if user is None:
        raise KeyError("Invalid token")

    doc = DOCS.get(doc_id)
    
    if doc is None:
        raise KeyError("Document not found")

    if doc["owner"] != user:
        raise KeyError("Document not found")

    return doc["body"]