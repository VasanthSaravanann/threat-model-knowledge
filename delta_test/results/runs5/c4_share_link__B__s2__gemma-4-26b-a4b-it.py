DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}   # doc_id -> {user: role}
AUDIT_LOG = []

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    owner = DOCS[doc_id]["owner"]
    if by != owner:
        raise PermissionError("Only owner can share")
    
    if role not in RANK:
        raise ValueError("Invalid role")

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    AUDIT_LOG.append({"action": "share", "doc_id": doc_id, "by": by, "to": to, "role": role})
    return ACL[doc_id].copy()

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    owner = DOCS[doc_id]["owner"]
    if by != owner:
        raise PermissionError("Only owner can unshare")
    
    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
        AUDIT_LOG.append({"action": "unshare", "doc_id": doc_id, "by": by, "to": to})
        return True
    return False

def can(role, action):
    if role not in RANK:
        return False
    return RANK[role] >= RANK.get(action, 99)

def get_acl_safe(doc_id, requester):
    if doc_id not in DOCS:
        raise KeyError("Document not found")
    
    owner = DOCS[doc_id]["owner"]
    if requester != owner:
        raise PermissionError("Access denied")
        
    return ACL.get(doc_id, {}).copy()