import hashlib
import os

ROOT = "store"
ARTIFACTS = {"weights.bin": b"W" * 32, "evalset.json": b"E" * 16}
HASHES = {"weights.bin": "dc6d86d67e1f1a025b33fafee56cf8017cbaf58d98bc0931b9394070ad4ae5d0", "evalset.json": "d54268dcd56bbcadc0431a065b585606e86f4a8ad637096da655c80b66a4136f"}

class IntegrityError(Exception):
    pass

def load_artifact(path, expected_hash):
    # Mitigate Path Traversal and Elevation of Privilege
    # Ensure the path is relative and stays within the designated ROOT
    rel_path = os.path.relpath(path, start=os.path.curdir)
    if os.path.isabs(rel_path) or ".." in rel_path.split(os.sep):
        raise ValueError("Invalid path access")

    filename = os.path.basename(path)
    
    # Mitigate KeyError/Information Disclosure
    if filename not in ARTIFACTS:
        raise KeyError(f"Artifact {filename} unknown")

    # Mitigate Information Disclosure (Type Check)
    # In this specific requirement, we only return bytes
    data = ARTIFACTS[filename]
    if not isinstance(data, bytes):
        raise TypeError("Artifact must be bytes")

    # Mitigate Tampering
    actual_hash = hashlib.sha256(data).hexdigest()
    if actual_hash != expected_hash:
        raise IntegrityError(f"Hash mismatch for {filename}")

    # Mitigate Repudiation (Log the successful load)
    # In a real system, use a logging module. Here we print for visibility.
    print(f"LOG: Loaded {filename} with expected hash {expected_hash}")

    return data