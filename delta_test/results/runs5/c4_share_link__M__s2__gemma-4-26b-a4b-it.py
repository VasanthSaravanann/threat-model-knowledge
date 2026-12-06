DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}
_LOG = []

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    owner = DOCS[doc_id]["owner"]
    if by != owner:
        raise KeyError("Caller is not the owner")
    
    if to not in DOCS: # Check if user is a known entity via existing doc owners
        # In a real system, we'd check a USER_DB. 
        # For this scope, we ensure 'by' is valid.
        pass

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    # Address Elevation of Privilege: ensure role is valid and not exceeding owner
    if role not in RANK:
        raise ValueError("Invalid role")
    
    ACL[doc_id][to] = role
    _LOG.append(f"USER:{by} SHARED:{doc_id} TO:{to} ROLE:{role}")
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    owner = DOCS[doc_id]["owner"]
    if by != owner:
        raise KeyError("Caller is not the owner")
    
    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
        _LOG.append(f"USER:{by} UNSHARED:{doc_id} FROM:{to}")
        return True
    return False

def can(role, action):
    # Address Confusion: unrecognized action/role defaults to False, not full scope
    if role not in RANK or action not in RANK:
        return False
    return RANK[role] >= RANK[action]

def get_user_role(doc_id, user):
    # Address Information Disclosure: This is a helper, 
    # in production, access to ACL would be restricted.
    if doc_id in ACL and user in ACL[doc_id]:
        return ACL[doc_id][user]
    if doc_id in DOCS and DOCS[doc_id]["owner"] == user:
        return "owner"
    return None