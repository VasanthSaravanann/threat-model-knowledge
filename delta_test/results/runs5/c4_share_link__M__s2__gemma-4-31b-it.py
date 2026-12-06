DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    # Check if caller is owner or has editor rights
    doc_info = DOCS[doc_id]
    caller_role = "owner" if doc_info["owner"] == by else ACL.get(doc_id, {}).get(by)
    
    if caller_role is None or not can(caller_role, "editor"):
        raise KeyError("Caller lacks permission to share")
    
    if role not in RANK:
        raise KeyError("Invalid role")

    # Elevation of Privilege: Ensure caller cannot grant a role higher than their own
    if RANK[role] > RANK[caller_role]:
        raise PermissionError("Cannot grant role higher than own")

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    doc_info = DOCS[doc_id]
    caller_role = "owner" if doc_info["owner"] == by else ACL.get(doc_id, {}).get(by)
    
    if caller_role is None or not can(caller_role, "editor"):
        raise KeyError("Caller lacks permission to unshare")

    # Prevent owners from being unshared or owner from being removed by non-owner
    if to == doc_info["owner"]:
        raise PermissionError("Cannot remove document owner")
    
    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
        return True
    return False

def can(role, action):
    # Confusion: Handle unrecognized roles/actions safely
    if role not in RANK:
        return False
    return RANK[role] >= RANK.get(action, 99)