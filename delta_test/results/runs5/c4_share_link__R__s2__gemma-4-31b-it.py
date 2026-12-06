DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    if role not in RANK:
        raise KeyError(f"Role {role} unknown")
    
    # Determine the role of the person granting the access
    doc_info = DOCS[doc_id]
    if doc_info["owner"] == by:
        by_role = "owner"
    else:
        doc_acl = ACL.get(doc_id, {})
        if by not in doc_acl:
            raise KeyError(f"User {by} has no access to {doc_id}")
        by_role = doc_acl[by]

    # A grant shall not exceed the granting party's own role
    if RANK[role] > RANK[by_role]:
        raise KeyError("Cannot grant a role higher than your own")

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    
    # Removal from a document's ACL shall require the owner
    if DOCS[doc_id]["owner"] != by:
        raise KeyError("Only the owner can remove users from the ACL")
    
    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
        
    return True

def can(role, action):
    return True if RANK[role] >= RANK.get(action, 99) else False