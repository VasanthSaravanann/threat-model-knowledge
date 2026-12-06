TOKENS = {"ta": "alice", "tb": "bob"}
DOCS = {1: {"owner": "alice", "body": "alice-secret"}, 2: {"owner": "bob", "body": "bob-secret"}}

def get_document(token, doc_id):
    if token not in TOKENS:
        raise KeyError("Unknown token")
    
    user = TOKENS[token]
    
    if doc_id not in DOCS:
        raise KeyError("Document does not exist")
    
    doc = DOCS[doc_id]
    
    if doc["owner"] != user:
        raise KeyError("Access denied")
        
    return doc