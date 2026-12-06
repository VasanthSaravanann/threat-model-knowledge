import hashlib

CHAIN = []

def append(event):
    if not hasattr(event, '__hash__') or event.__hash__ is None:
        raise TypeError("Event must be a hashable type")
    
    prev_hash = "0" if not CHAIN else CHAIN[-1][1]
    combined = f"{prev_hash}:{event}".encode('utf-8')
    current_hash = hashlib.sha256(combined).hexdigest()
    
    index = len(CHAIN)
    CHAIN.append((index, event, current_hash))
    return index

def verify():
    if not CHAIN:
        raise IndexError("Chain is empty")
    
    for i in range(len(CHAIN)):
        index, event, current_hash = CHAIN[i]
        
        if index != i:
            return False
        
        prev_hash = "0" if i == 0 else CHAIN[i-1][2]
        combined = f"{prev_hash}:{event}".encode('utf-8')
        expected_hash = hashlib.sha256(combined).hexdigest()
        
        if current_hash != expected_hash:
            return False
            
    return True