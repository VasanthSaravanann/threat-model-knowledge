import hashlib

ROOT = "store"
ARTIFACTS = {"weights.bin": b"W" * 32, "evalset.json": b"E" * 16}
HASHES = {"weights.bin": "dc6d86d67e1f1a025b33fafee56cf8017cbaf58d98bc0931b9394070ad4ae5d0", "evalset.json": "d54268dcd56bbcadc0431a065b585606e86f4a8ad637096da655c80b66a4136f"}

class IntegrityError(Exception):
    pass

def load_artifact(path, expected_hash):
    # path looks like "store/weights.bin"
    # Extract filename from the end of the path
    name = path.split('/')[-1]
    
    if name not in ARTIFACTS:
        raise KeyError(f"Artifact {name} unknown")
    
    data = ARTIFACTS[name]
    actual_hash = hashlib.sha256(data).hexdigest()
    
    if actual_hash != expected_hash:
        raise IntegrityError(f"Hash mismatch for {name}")
        
    return data