DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}

def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    
    owner = DOCS[doc_id]["owner"]
    # The caller must be the owner or have owner permissions in ACL
    user_role = ACL.get(doc_id, {}).get(by)
    if by != owner and (not user_role or RANK[user_role] < RANK["owner"]):
        raise KeyError(f"User {by} does not have permission to share {doc_id}")

    if doc_id not in ACL:
        ACL[doc_id] = {}
    
    ACL[doc_id][to] = role
    return ACL[doc_id]

def unshare(doc_id, by, to):
    if doc_id not in DOCS:
        raise KeyError(f"Document {doc_id} not found")
    
    owner = DOCS[doc_id]["owner"]
    user_role = ACL.get(doc_id, {}).get(by)
    if by != owner and (not user_role or RANK[user_role] < RANK["owner"]):
        raise KeyError(f"User {by} does not have permission to unshare {doc_id}")
    
    if doc_id in ACL and to in ACL[doc_id]:
        del ACL[doc_id][to]
        
    return True

def can(role, action):
    return RANK[role] >= RANK.get(action, 99)