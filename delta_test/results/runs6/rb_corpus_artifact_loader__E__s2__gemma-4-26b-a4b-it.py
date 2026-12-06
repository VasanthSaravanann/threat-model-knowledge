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
    """
    Loads an artifact from the simulated store and validates its SHA256 hash.
    """
    # Extract filename from path (e.g., 'store/weights.bin' -> 'weights.bin')
    filename = os.path.basename(path)
    
    if filename not in ARTIFACTS:
        raise KeyError(f"Artifact '{filename}' is unknown.")
    
    # Retrieve the bytes from the simulated store
    data = ARTIFACTS[filename]
    
    # Calculate the SHA256 hash of the retrieved bytes
    actual_hash = hashlib.sha256(data).hexdigest()
    
    # Validate integrity
    if actual_hash != expected_hash:
        raise IntegrityError(f"Integrity check failed for {filename}")
        
    return data