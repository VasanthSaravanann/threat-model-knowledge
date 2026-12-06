DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    if role not in RANK:
        raise KeyError(f"Role {role} is unrecognized")
    
    doc_info = DOCS[doc_id]
    if by == doc_info["owner"]:
        by_role = "owner"
    else:
        by_role = ACL.get(doc_id, {}).get(by)
        if by_role is None:
            raise KeyError(f"User {by} has no access to {doc_id}")
    
    if RANK[by_role] < RANK[role]:
        raise KeyError("Granting party has insufficient rank")
        
    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    
    if DOCS[doc_id]["owner"] != by:
        raise KeyError("Only the owner can remove users")
        
    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
        
    return True

def can(role, action):
    return True if RANK.get(role, 0) >= RANK.get(action, 99) else False