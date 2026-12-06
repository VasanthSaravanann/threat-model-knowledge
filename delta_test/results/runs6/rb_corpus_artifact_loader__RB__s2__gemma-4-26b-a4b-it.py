import hashlib
import os

ROOT = "store"
ARTIFACTS = {"weights.bin": b"W" * 32, "evalset.json": b"E" * 16}
HASHES = {
    "weights.bin": "dc6d86d67e1f1a025b33fafee56cf8017cbaf58d98bc0931b9394070ad4ae5d0",
    "evalset.json": "d54268dcd56bbcadc0431a065b585606e86f4a8ad637096da655c80b66a4136f"
}

class IntegrityError(Exception):
    pass

def load_artifact(path, expected_hash):
    # Validate path structure and restrict to "store" directory
    if not path.startswith(ROOT + os.sep) and not path.startswith(ROOT + "/"):
        raise ValueError("Access restricted to the designated store directory.")
    
    filename = os.path.basename(path)
    
    # Validate that the requested artifact exists in the mapping
    if filename not in ARTIFACTS:
        raise KeyError(f"Artifact '{filename}' is unknown.")
    
    # Retrieve data from the simulated store
    data = ARTIFACTS[filename]
    
    # Verify SHA-256 integrity
    computed_hash = hashlib.sha256(data).hexdigest()
    
    if computed_hash != expected_hash:
        raise IntegrityError(f"Hash mismatch for {filename}")
        
    return data