DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    # Determine caller's role
    caller_role = None
    if DOCS[doc_id]["owner"] == by:
        caller_role = "owner"
    elif doc_id in ACL and by in ACL[doc_id]:
        caller_role = ACL[doc_id][by]
    
    if caller_role is None:
        raise KeyError("Caller has no access to this document")
    
    if role not in RANK:
        raise ValueError("Invalid role")

    # Only owners or editors can share (assuming editor is minimum required to manage ACL)
    if RANK[caller_role] < RANK["editor"]:
        raise PermissionError("Insufficient privileges to share")

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    caller_role = None
    if DOCS[doc_id]["owner"] == by:
        caller_role = "owner"
    elif doc_id in ACL and by in ACL[doc_id]:
        caller_role = ACL[doc_id][by]
        
    if caller_role is None:
        raise KeyError("Caller has no access")

    # Only those with rank >= target's rank can remove them, and only owners can remove editors
    target_role = ACL.get(doc_id, {}).get(to)
    if target_role is None:
        return False
        
    if RANK[caller_role] < RANK[target_role]:
        raise PermissionError("Insufficient privileges to unshare")

    # Owners cannot be removed from ACL via unshare if they are the primary owner
    if to == DOCS[doc_id]["owner"]:
        raise PermissionError("Cannot unshare the document owner")

    del ACL[doc_id][to]
    return True

def can(role, action):
    if role not in RANK:
        return False
    return RANK[role] >= RANK.get(action, 99)