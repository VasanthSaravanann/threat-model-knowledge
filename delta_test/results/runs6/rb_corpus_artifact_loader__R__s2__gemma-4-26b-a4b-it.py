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
        raise ValueError("Absolute paths are not allowed.")

    # Reject paths containing parent-directory segments
    if ".." in os.path.normpath(path):
        raise ValueError("Parent-directory segments are not allowed.")

    # Ensure the path stays under the artifact root and is correctly structured
    # In this specific mock implementation, we extract the filename to look up in ARTIFACTS
    filename = os.path.basename(path)
    
    # Validate that the path starts with the expected root/directory structure
    # Since we are simulating a filesystem via a dict, we check if the filename exists
    if filename not in ARTIFACTS:
        raise KeyError(f"Artifact '{filename}' is unknown.")

    # Verify the path prefix matches the expected ROOT/filename pattern
    # For the purpose of this logic, we check if path is 'store/filename'
    if path != f"{ROOT}/{filename}":
        raise ValueError("Path must be within the artifact root.")

    data = ARTIFACTS[filename]
    actual_hash = hashlib.sha256(data).hexdigest()

    if actual_hash != expected_hash:
        raise IntegrityError("Artifact integrity check failed.")

    return data