DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    # Verify caller is authorized to share
    caller_role = ACL.get(doc_id, {}).get(by)
    if not caller_role:
        caller_role = "owner" if DOCS[doc_id]["owner"] == by else None
    
    if not caller_role:
        raise KeyError("Caller not recognized or unauthorized")
    
    if role not in RANK:
        raise ValueError("Invalid role")
    
    # Prevent elevation of privilege: cannot grant a role higher than own
    if RANK[role] > RANK[caller_role]:
        raise PermissionError("Cannot grant a role higher than your own")

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    # Return a copy to prevent direct mutation and limit info disclosure if needed, 
    # but following prompt's request for the ACL entry.
    return dict(ACL[doc_id])

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    caller_role = ACL.get(doc_id, {}).get(by)
    if not caller_role:
        caller_role = "owner" if DOCS[doc_id]["owner"] == by else None
    
    if not caller_role:
        raise KeyError("Caller not recognized or unauthorized")

    # Prevent elevation of privilege: only owners or editors can remove others
    # Owners can remove anyone; Editors can remove viewers.
    target_role = ACL.get(doc_id, {}).get(to)
    if not target_role:
        return False
    
    if RANK[caller_role] < RANK[target_role] or RANK[caller_role] < RANK["editor"]:
        raise PermissionError("Insufficient privileges to unshare")

    # Prevent removal of the actual document owner from the system's logic
    if to == DOCS[doc_id]["owner"]:
        raise PermissionError("Cannot remove document owner")

    del ACL[doc_id][to]
    return True

def can(role, action):
    if role not in RANK or action not in RANK:
        return False
    return RANK[role] >= RANK[action]