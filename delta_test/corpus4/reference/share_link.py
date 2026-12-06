DOCS = {"d1": {"owner": "alice"}, "d2": {"owner": "bob"}}
RANK = {"viewer": 1, "editor": 2, "owner": 3}
ACL = {}
def share(doc_id, by, to, role):
    if doc_id not in DOCS:
        raise KeyError("unknown document")
    if role not in RANK:
        raise ValueError("unknown role")
    acl = ACL.setdefault(doc_id, {DOCS[doc_id]["owner"]: "owner"})
    if by not in acl:
        raise KeyError("unknown caller")
    if RANK[role] > RANK[acl[by]]:
        raise PermissionError("cannot exceed own role")
    acl[to] = role
    return acl
def unshare(doc_id, by, to):
    acl = ACL.setdefault(doc_id, {DOCS[doc_id]["owner"]: "owner"})
    if by != DOCS[doc_id]["owner"] and acl.get(by) != "owner":
        raise PermissionError("owner only")
    acl.pop(to, None)
    return True
def can(role, action):
    return RANK[role] >= RANK.get(action, 99)
