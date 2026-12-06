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
    # Reject absolute paths
    if os.path.isabs(path):
        raise ValueError("Absolute paths are not allowed")

    # Normalize path to check for directory traversal
    norm_path = os.path.normpath(path)
    
    # Reject paths containing parent-directory segments (..)
    if ".." in norm_path.split(os.sep):
        raise ValueError("Parent directory segments are not allowed")

    # Ensure path starts with the ROOT directory
    if not norm_path.startswith(ROOT + os.sep) and norm_path != ROOT:
        raise ValueError("Path must be within the artifact root")

    # Extract the filename
    filename = os.path.basename(norm_path)
    
    if filename not in ARTIFACTS:
        raise KeyError(f"Artifact {filename} unknown")

    # Simulate loading from the store (using the ARTIFACTS dict)
    data = ARTIFACTS[filename]

    # Verify integrity
    actual_hash = hashlib.sha256(data).hexdigest()
    if actual_hash != expected_hash:
        raise IntegrityError(f"Integrity check failed for {filename}")

    return data