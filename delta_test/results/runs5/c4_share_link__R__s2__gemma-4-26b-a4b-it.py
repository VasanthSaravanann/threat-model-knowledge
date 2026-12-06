DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError("Document unknown")
    
    # Check if 'by' is a valid user (exists in DOCS as owner or in any ACL)
    # For the scope of this logic, we assume 'by' must be the owner or have a role in ACL
    user_role = None
    if DOCS[doc_id]["owner"] == by:
        user_role = "owner"
    elif doc_id in ACL and by in ACL[doc_id]:
        user_role = ACL[doc_id][by]
    
    if user_role is None:
        raise KeyError("Caller unknown")
    
    if role not in RANK:
        raise ValueError("Unrecognised role")
        
    if RANK[role] > RANK[user_role]:
        raise ValueError("Grant cannot exceed grantor's role")
        
    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError("Document unknown")
    
    if DOCS[doc_id]["owner"] != by:
        raise PermissionError("Only owner can unshare")
        
    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
        return True
    return False

def can(role, action):
    return RANK[role] >= RANK.get(action, 99)