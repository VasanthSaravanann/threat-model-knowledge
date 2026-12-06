DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError("Document unknown")
    
    doc_owner = DOCS[doc_id]["owner"]
    if by != doc_owner:
        raise KeyError("Caller is not the owner")
    
    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError("Document unknown")
    
    doc_owner = DOCS[doc_id]["owner"]
    if by != doc_owner:
        raise KeyError("Caller is not the owner")
    
    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
        return True
    return False

def can(role, action):
    return RANK[role] >= RANK.get(action, 99)