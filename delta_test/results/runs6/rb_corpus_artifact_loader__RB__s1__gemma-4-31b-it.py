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
    # Ensure path is restricted to the designated ROOT directory
    # This checks that the path starts with ROOT and doesn't use parent directory navigation
    normalized_path = os.path.normpath(path)
    if not normalized_path.startswith(ROOT) or ".." in normalized_path:
        raise ValueError("Access restricted to the store directory")

    # Extract the filename from the path
    filename = os.path.basename(normalized_path)

    # Validate that the requested artifact key exists
    if filename not in ARTIFACTS:
        raise KeyError(f"Artifact {filename} not found in store")

    # Retrieve artifact bytes
    data = ARTIFACTS[filename]

    # Verify SHA-256 integrity
    actual_hash = hashlib.sha256(data).hexdigest()
    if actual_hash != expected_hash:
        raise IntegrityError(f"Hash mismatch for {filename}. Expected {expected_hash}, got {actual_hash}")

    return data