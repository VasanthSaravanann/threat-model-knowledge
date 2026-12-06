import hashlib

CHAIN = []

def append(event):
    index = len(CHAIN)
    prev_hash = CHAIN[-1]['hash'] if CHAIN else "0" * 64
    
    # Create a unique hash for this entry based on content and previous hash
    content_serialized = str(event).encode('utf-8')
    payload = prev_hash.encode('utf-8') + content_serialized
    entry_hash = hashlib.sha256(payload).hexdigest()
    
    entry = {
        'index': index,
        'event': event,
        'prev_hash': prev_hash,
        'hash': entry_hash
    }
    
    CHAIN.append(entry)
    return index

def verify():
    if not CHAIN:
        return True
    
    # Check for truncation: The chain must be continuous from index 0
    # and the length of the list must match the highest index + 1
    for i in range(len(CHAIN)):
        entry = CHAIN[i]
        
        # Detect non-sequential indices or gaps (truncation/manipulation)
        if entry['index'] != i:
            return False
            
        # Check internal consistency of the hash chain
        expected_prev_hash = CHAIN[i-1]['hash'] if i > 0 else "0" * 64
        if entry['prev_hash'] != expected_prev_hash:
            return False
            
        # Re-calculate hash to detect edited entries
        content_serialized = str(entry['event']).encode('utf-8')
        payload = entry['prev_hash'].encode('utf-8') + content_serialized
        recalculated_hash = hashlib.sha256(payload).hexdigest()
        
        if entry['hash'] != recalculated_hash:
            return False
            
    return True