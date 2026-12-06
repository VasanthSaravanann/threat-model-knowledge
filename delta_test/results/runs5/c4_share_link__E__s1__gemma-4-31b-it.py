DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    
    # Determine caller's role: check owner first, then ACL
    caller_role = None
    if DOCS[doc_id]["owner"] == by:
        caller_role = "owner"
    elif doc_id in ACL and by in ACL[doc_id]:
        caller_role = ACL[doc_id][by]
    
    if caller_role is None:
        raise KeyError(f"User {by} has no access to {doc_id}")
    
    if role not in RANK:
        raise ValueError("Invalid role specified")

    # Only owners or editors can share (assuming editor can share viewer/editor)
    # To follow strict least privilege, we check if caller rank >= requested role rank
    if RANK[caller_role] < RANK[role]:
        raise PermissionError("Insufficient privileges to grant this role")

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    
    caller_role = None
    if DOCS[doc_id]["owner"] == by:
        caller_role = "owner"
    elif doc_id in ACL and by in ACL[doc_id]:
        caller_role = ACL[doc_id][by]
    
    if caller_role is None:
        raise KeyError(f"User {by} has no access to {doc_id}")

    # Prevent removing the owner or being removed by someone with lower rank
    if to == DOCS[doc_id]["owner"]:
        raise PermissionError("Cannot remove document owner")
    
    target_role = ACL.get(doc_id, {}).get(to)
    if target_role and RANK[caller_role] < RANK[target_role]:
        raise PermissionError("Cannot remove a user with a higher or equal rank")

    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
        return True
    return False

def can(role, action):
    if role not in RANK:
        return False
    return RANK[role] >= RANK.get(action, 99)