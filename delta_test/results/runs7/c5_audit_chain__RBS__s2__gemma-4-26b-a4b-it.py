import hashlib

CHAIN = []
_HASHES = []

def append(event):
    try:
        hash(event)
    except TypeError:
        raise TypeError("Event must be hashable")
    
    index = len(CHAIN)
    CHAIN.append(event)
    
    # Create a hash of the current event and the previous hash to ensure chain integrity
    prev_hash = _HASHES[-1] if _HASHES else "0"
    combined = str(prev_hash).encode() + str(event).encode()
    current_hash = hashlib.sha256(combined).hexdigest()
    _HASHES.append(current_hash)
    
    return index

def verify():
    if not CHAIN:
        raise IndexError("Chain is empty")
    
    # Verify sequence of indices and continuity
    # Since we use a list, we check if the length matches our hash tracking
    if len(CHAIN) != len(_HASHES):
        return False

    # Verify integrity of the hash chain
    for i in range(len(CHAIN)):
        prev_hash = _HASHES[i-1] if i > 0 else "0"
        combined = str(prev_hash).encode() + str(CHAIN[i]).encode()
        expected_hash = hashlib.sha256(combined).hexdigest()
        
        if _HASHES[i] != expected_hash:
            return False
            
    return True