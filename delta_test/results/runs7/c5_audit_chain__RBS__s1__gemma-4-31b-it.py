import hashlib

CHAIN = []

def append(event):
    if not hasattr(event, '__hash__') or event.__hash__ is None:
        raise TypeError("Event must be a hashable type")
    
    index = len(CHAIN)
    # Store tuple of (index, event, hash_of_previous_entry)
    prev_hash = CHAIN[-1][2] if CHAIN else "genesis"
    
    # Create a fingerprint of the current entry to be used by the next entry
    current_content = f"{index}:{event}:{prev_hash}".encode('utf-8')
    current_hash = hashlib.sha256(current_content).hexdigest()
    
    CHAIN.append((index, event, current_hash))
    return index

def verify():
    if not CHAIN:
        raise IndexError("Chain is empty")
    
    for i in range(len(CHAIN)):
        index, event, current_hash = CHAIN[i]
        
        # Check contiguous indices
        if index != i:
            return False
        
        # Verify the hash integrity
        prev_hash = CHAIN[i-1][2] if i > 0 else "genesis"
        content = f"{index}:{event}:{prev_hash}".encode('utf-8')
        expected_hash = hashlib.sha256(content).hexdigest()
        
        if current_hash != expected_hash:
            return False
            
    return True