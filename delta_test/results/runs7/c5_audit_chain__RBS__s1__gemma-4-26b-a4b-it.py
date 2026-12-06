import hashlib

CHAIN = []
_HASHES = []

def append(event):
    try:
        hash(event)
    except TypeError:
        raise TypeError("Event must be a hashable type.")
    
    CHAIN.append(event)
    
    # Calculate hash of the current event and the previous hash to create a chain
    prev_hash = _HASHES[-1] if _HASHES else b'0' * 64
    current_hash = hashlib.sha256(prev_hash + str(event).encode()).digest()
    _HASHES.append(current_hash)
    
    return len(CHAIN) - 1

def verify():
    if not CHAIN:
        raise IndexError("Chain is empty.")
    
    # Verify sequence of indices and continuity
    # Since we use a list and append, the indices are implicitly 0 to len-1
    # We must verify that the integrity of the data matches the stored hashes
    
    current_prev_hash = b'0' * 64
    for i in range(len(CHAIN)):
        expected_hash = hashlib.sha256(current_prev_hash + str(CHAIN[i]).encode()).digest()
        if expected_hash != _HASHES[i]:
            return False
        current_prev_hash = expected_hash
        
    return True