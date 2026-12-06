DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError("Document unknown")
    
    # Check if 'by' is a valid user in the system (via DOCS owners)
    all_users = {info["owner"] for info in DOCS.values()}
    if by not in all_users:
        raise KeyError("Caller unknown")
    
    if role not in RANK:
        raise ValueError("Unrecognised role")

    # Determine 'by' role on this document
    # If 'by' is the owner, role is 'owner'
    # Otherwise, check ACL
    if DOCS[doc_id]["owner"] == by:
        by_role = "owner"
    else:
        by_role = ACL.get(doc_id, {}).get(by)
    
    if not by_role or RANK[by_role] < RANK[role]:
        raise ValueError("Grant cannot exceed granting party's role")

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