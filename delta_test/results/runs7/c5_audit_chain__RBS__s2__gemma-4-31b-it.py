import hashlib

CHAIN = []

def append(event):
    if not hasattr(event, '__hash__') or event.__hash__ is None:
        raise TypeError("Event must be a hashable type")
    
    index = len(CHAIN)
    # Store as (index, event, hash_of_previous_block)
    # For the first element, previous_hash is a seed
    prev_hash = CHAIN[-1][2] if CHAIN else "initial_seed"
    
    # Create a unique fingerprint for this entry based on index, event, and previous hash
    content = f"{index}:{event}:{prev_hash}".encode('utf-8')
    current_hash = hashlib.sha256(content).hexdigest()
    
    CHAIN.append((index, event, current_hash))
    return index

def verify():
    if not CHAIN:
        raise IndexError("Chain is empty")
    
    prev_hash = "initial_seed"
    for i in range(len(CHAIN)):
        idx, event, stored_hash = CHAIN[i]
        
        # Check index continuity
        if idx != i:
            return False
        
        # Recompute hash to verify integrity and chain linkage
        content = f"{idx}:{event}:{prev_hash}".encode('utf-8')
        computed_hash = hashlib.sha256(content).hexdigest()
        
        if computed_hash != stored_hash:
            return False
        
        prev_hash = stored_hash
        
    return True