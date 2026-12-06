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
    Loads an artifact from the ARTIFACTS dictionary after validating
    path security and cryptographic integrity.
    """
    # Path Traversal & Elevation of Privilege mitigation
    # Extract filename to ensure we only access keys within the controlled ARTIFACTS map
    filename = os.path.basename(path)
    
    if filename not in ARTIFACTS:
        raise KeyError(f"Artifact '{filename}' is unknown.")
    
    if filename not in HASHES:
        raise KeyError(f"No hash record for '{filename}'.")

    # Verify the requested expected_hash matches the registry for this file
    if expected_hash != HASHES[filename]:
        raise IntegrityError("Provided expected hash does not match registry.")

    # Retrieve bytes (Simulating file read from memory-store)
    # Denial of Service mitigation: In a real filesystem, we would use a chunked 
    # hash update and a size limit. Here, we use the provided ARTIFACTS.
    data = ARTIFACTS[filename]

    # Tampering mitigation: Verify SHA256 digest
    actual_hash = hashlib.sha256(data).hexdigest()
    if actual_hash != expected_hash:
        raise IntegrityError(f"Integrity check failed for {filename}.")

    # Repudiation mitigation: Log the successful load (Standard output/logging)
    print(f"LOG: Loaded {filename} with hash {actual_hash}")

    # Information Disclosure mitigation: Return as bytes (consistent type)
    return data