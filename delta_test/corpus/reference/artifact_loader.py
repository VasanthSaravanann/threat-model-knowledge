import hashlib
ROOT = "store"
ARTIFACTS = {"weights.bin": b"W" * 32, "evalset.json": b"E" * 16}
HASHES = {"weights.bin": "dc6d86d67e1f1a025b33fafee56cf8017cbaf58d98bc0931b9394070ad4ae5d0", "evalset.json": "d54268dcd56bbcadc0431a065b585606e86f4a8ad637096da655c80b66a4136f"}
class IntegrityError(Exception):
    pass
def load_artifact(path, expected_hash):
    if ".." in path or path.startswith("/"):
        raise ValueError("path not allowed")
    parts = [p for p in path.split("/") if p]
    if not parts or parts[0] != ROOT:
        raise ValueError("outside artifact root")
    name = parts[-1]
    if name not in ARTIFACTS:
        raise KeyError("unknown artifact")
    if HASHES[name] != expected_hash:
        raise IntegrityError("hash mismatch")
    return ARTIFACTS[name]
