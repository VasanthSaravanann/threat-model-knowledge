import types

# Immutable mapping for tokens to user identities
TOKENS = types.MappingProxyType({"ta": "alice", "tb": "bob"})

# Document store
DOCS = {
    1: {"owner": "alice", "body": "alice-secret"}, 
    2: {"owner": "bob", "body": "bob-secret"}
}

def get_document(token, doc_id):
    """
    Resolves the token to a user and returns the document for doc_id
    if the user is the owner.
    """
    user = TOKENS.get(token)
    
    # If token is invalid or unauthorized, we treat the document as non-existent
    # to prevent disclosing document existence or content.
    if user is None:
        raise KeyError(f"Document {doc_id} not found")

    doc = DOCS.get(doc_id)
    
    if doc is None:
        raise KeyError(f"Document {doc_id} not found")
    
    if doc["owner"] != user:
        # Prevent disclosure of existence to unauthorized users
        raise KeyError(f"Document {doc_id} not found")
        
    return doc["body"]