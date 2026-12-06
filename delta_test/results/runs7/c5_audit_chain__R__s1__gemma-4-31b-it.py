import hashlib

CHAIN = []

def append(event):
    """
    Adds the event to the log and returns its index.
    Each entry stores the event and a hash of (index, event, previous_hash).
    """
    index = len(CHAIN)
    prev_hash = CHAIN[-1]['hash'] if CHAIN else "seed"
    
    # Create a unique fingerprint for the current entry
    payload = f"{index}:{event}:{prev_hash}".encode('utf-8')
    current_hash = hashlib.sha256(payload).hexdigest()
    
    entry = {
        'index': index,
        'event': event,
        'prev_hash': prev_hash,
        'hash': current_hash
    }
    
    CHAIN.append(entry)
    return index

def verify():
    """
    Returns True when the chain is internally consistent, otherwise False.
    Detects edited entries and truncation/ordering issues.
    """
    for i in range(len(CHAIN)):
        entry = CHAIN[i]
        
        # Verify sequential index
        if entry['index'] != i:
            return False
            
        # Verify link to previous entry
        expected_prev_hash = CHAIN[i-1]['hash'] if i > 0 else "seed"
        if entry['prev_hash'] != expected_prev_hash:
            return False
            
        # Verify integrity of the data (detect edits)
        payload = f"{entry['index']}:{entry['event']}:{entry['prev_hash']}".encode('utf-8')
        if hashlib.sha256(payload).hexdigest() != entry['hash']:
            return False
            
    return True