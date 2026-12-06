DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def can(role, action):
    return RANK.get(role, 0) >= RANK.get(action, 99)

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    
    # Determine caller's role
    caller_role = "owner" if DOCS[doc_id]["owner"] == by else ACL.get(doc_id, {}).get(by)
    
    if caller_role is None:
        raise KeyError(f"User {by} has no access to document {doc_id}")
    
    # Elevation of Privilege check: Caller cannot grant a role higher than their own
    if not can(caller_role, role):
        raise PermissionError(f"User {by} cannot grant role {role}")
    
    # Prevent invalid roles
    if role not in RANK:
        raise ValueError(f"Invalid role {role}")

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    
    caller_role = "owner" if DOCS[doc_id]["owner"] == by else ACL.get(doc_id, {}).get(by)
    
    if caller_role is None:
        raise KeyError(f"User {by} has no access to document {doc_id}")
    
    # Only editors or owners can remove access
    if not can(caller_role, "editor"):
        raise PermissionError(f"User {by} lacks permission to unshare")

    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
    
    return True