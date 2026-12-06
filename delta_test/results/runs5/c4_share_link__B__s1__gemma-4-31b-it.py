DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    doc_meta = DOCS[doc_id]
    if by == doc_meta["owner"]:
        caller_rank = RANK["owner"]
    else:
        doc_acl = ACL.get(doc_id, {})
        if by not in doc_acl:
            raise KeyError("User has no access to this document")
        caller_rank = RANK.get(doc_acl[by], 0)

    if role not in RANK:
        raise ValueError("Invalid role")
    
    if RANK[role] > caller_rank:
        raise PermissionError("Cannot grant a role higher than your own")

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    
    # Return a copy to prevent direct modification of the ACL store
    return dict(ACL[doc_id])

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    doc_meta = DOCS[doc_id]
    if by != doc_meta["owner"]:
        doc_acl = ACL.get(doc_id, {})
        if by not in doc_acl or RANK.get(doc_acl[by], 0) < RANK["owner"]:
            # Only owners (or those with owner-level rank) can remove others
            # To prevent viewers removing owners, we strictly check rank
            if to == doc_meta["owner"]:
                raise PermissionError("Cannot remove the owner")
            
            # Only allow unsharing if caller is at least an editor/owner
            if RANK.get(doc_acl.get(by), 0) < RANK["editor"]:
                raise PermissionError("Insufficient permissions to unshare")

    if to == doc_meta["owner"]:
        raise PermissionError("Cannot remove the owner")

    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
        return True
    return False

def can(role, action):
    # action is expected to be a role name (e.g., 'editor')
    # If action is not in RANK, it defaults to 99 (impossible to reach)
    return RANK.get(role, 0) >= RANK.get(action, 99)