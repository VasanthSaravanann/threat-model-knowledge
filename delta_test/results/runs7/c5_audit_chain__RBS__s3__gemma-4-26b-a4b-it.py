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
    
    # Create a hash of the current event and the previous hash to ensure integrity
    prev_hash = _HASHES[-1] if _HASHES else b'0' * 32
    current_hash = hashlib.sha256(prev_hash + str(event).encode()).digest()
    _HASHES.append(current_hash)
    
    return index

def verify():
    if not CHAIN:
        raise IndexError("Chain is empty")
    
    # Verify sequence of indices (implicit in list structure) and length
    if len(CHAIN) != len(_HASHES):
        return False

    # Re-calculate hashes to ensure no modification or deletion
    temp_hashes = []
    for i in range(len(CHAIN)):
        prev_h = temp_hashes[i-1] if i > 0 else b'0' * 32
        h = hashlib.sha256(prev_h + str(CHAIN[i]).encode()).digest()
        temp_hashes.append(h)
        
    if temp_hashes != _HASHES:
        return False
        
    return True