DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    
    # Check if 'by' is the owner or has owner rights in ACL
    owner = DOCS[doc_id]["owner"]
    if by != owner:
        doc_acl = ACL.get(doc_id, {})
        if doc_acl.get(by) != "owner":
            raise KeyError(f"User {by} does not have permission to share")

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    
    owner = DOCS[doc_id]["owner"]
    if by != owner:
        doc_acl = ACL.get(doc_id, {})
        if doc_acl.get(by) != "owner":
            raise KeyError(f"User {by} does not have permission to unshare")

    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
    
    return True

def can(role, action):
    return RANK[role] >= RANK.get(action, 99)