TOKENS = {"ta": "alice", "tb": "bob"}
DOCS = {1: {"owner": "alice", "body": "alice-secret"}, 2: {"owner": "bob", "body": "bob-secret"}}

def get_document(token, doc_id):
    user = TOKENS.get(token)
    if not user:
        raise KeyError("Invalid token")
    
    doc = DOCS.get(doc_id)
    if not doc:
        raise KeyError("Document not found")
    
    if doc["owner"] != user:
        raise KeyError("Permission denied")
        
    return doc