DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    doc_owner = DOCS[doc_id]["owner"]
    
    # Check if the caller is the owner or has sufficient rank to share
    # For this implementation, we assume only the owner can share
    if by != doc_owner:
        raise KeyError("Caller is not authorized to share this document")
    
    if role not in RANK:
        raise KeyError("Invalid role")

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    doc_owner = DOCS[doc_id]["owner"]
    if by != doc_owner:
        raise KeyError("Caller is not authorized to unshare this document")
    
    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
        return True
    return False

def can(role, action):
    if role not in RANK:
        return False
    return RANK[role] >= RANK.get(action, 99)