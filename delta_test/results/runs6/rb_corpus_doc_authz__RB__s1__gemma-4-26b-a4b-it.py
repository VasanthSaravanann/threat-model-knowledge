from types import MappingProxyType

TOKENS = MappingProxyType(MappingProxyType({"ta": "alice", "tb": "bob"}))
DOCS = MappingProxyType(MappingProxyType({
    1: MappingProxyType({"owner": "alice", "body": "alice-secret"}),
    2: MappingProxyType({"owner": "bob", "body": "bob-secret"})
}))

def get_document(token, doc_id):
    user = TOKENS.get(token)
    doc = DOCS.get(doc_id)

    if user is None or doc is None or doc["owner"] != user:
        raise KeyError("Document not found")

    return doc["body"]