TOKENS = {"ta": "alice", "tb": "bob"}
DOCS = {1: {"owner": "alice", "body": "alice-secret"}, 2: {"owner": "bob", "body": "bob-secret"}}

def get_document(token, doc_id):
    user = TOKENS.get(token)
    doc = DOCS.get(doc_id)
    
    if not doc or doc["owner"] != user:
        raise KeyError(f"Document {doc_id} not found or access denied")
        
    return doc