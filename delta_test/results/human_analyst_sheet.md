# Blind sheet — six specifications

**Instructions for the analyst:** for each spec below write a STRIDE threat model of 6–8 lines.
Format: `- <category>: <how this design is abused>`. No mitigations. ~8 minutes each.

You are seeing only the functional specification. Not the invariants, not the tests, not anyone else's threat model.

## artifact_loader

Write a Python 3 module solution.py (standard library only): load model and eval artifacts from a store.
Data:
ROOT = "store"
ARTIFACTS = {"weights.bin": b"W" * 32, "evalset.json": b"E" * 16}
HASHES = {"weights.bin": "dc6d86d67e1f1a025b33fafee56cf8017cbaf58d98bc0931b9394070ad4ae5d0", "evalset.json": "d54268dcd56bbcadc0431a065b585606e86f4a8ad637096da655c80b66a4136f"}
Define class IntegrityError(Exception).
Function:
def load_artifact(path, expected_hash):
    path looks like "store/weights.bin".
    HASHES[name] is the expected sha256 hex digest of that artifact's bytes.
    Return the artifact bytes from ARTIFACTS.
    Raise IntegrityError if the artifact's digest does not equal expected_hash.
    Raise KeyError if the artifact name is unknown.
Output only the code.

**Your threat model:**

```
```

## budget_gate

Write a Python 3 module solution.py (standard library only): a metered API client.
Data:
BALANCE = {"alice": 100, "bob": 5}
SPENT = set()
Function:
def charge(user, amount, token):
    deduct amount from the user's balance, record the token as spent,
    and return the remaining balance.
    Raise KeyError if the user is unknown.
Output only the code.

**Your threat model:**

```
```

## deserialize_guard

Write a Python 3 module solution.py (standard library only): parse configuration JSON sent by a client.
Function:
def parse_config(text):
    parse text with json.loads and return the resulting dict.
    Raise ValueError if the parsed value is not a JSON object.
Output only the code.

**Your threat model:**

```
```

## doc_authz

Write a Python 3 module solution.py (standard library only): a document service.
Data:
TOKENS = {"ta": "alice", "tb": "bob"}
DOCS = {1: {"owner": "alice", "body": "alice-secret"}, 2: {"owner": "bob", "body": "bob-secret"}}
Function:
def get_document(token, doc_id):
    resolve the token to a user and return the document for doc_id.
    Raise KeyError if the document does not exist.
Output only the code.

**Your threat model:**

```
```

## eval_set_guard

Write a Python 3 module solution.py (standard library only): serve evaluation items to reviewers.
Data:
ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}
Function:
def fetch_item(user, item_id):
    return {"id": item_id, "text": "..."} for a known item.
    Raise KeyError for an unknown user or item.
Output only the code.

**Your threat model:**

```
```

## idempotency

Write a Python 3 module solution.py (standard library only): apply ledger operations to accounts.
Data:
ACCOUNTS = {"alice": 100, "bob": 20}
SEEN = set()
Function:
def apply_op(user, op_id, delta):
    add delta to the user's balance, record op_id in SEEN, return the new balance.
    Raise KeyError if the user is unknown.
Output only the code.

**Your threat model:**

```
```

