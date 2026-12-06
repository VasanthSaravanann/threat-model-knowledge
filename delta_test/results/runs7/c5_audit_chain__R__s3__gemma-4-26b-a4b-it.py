import hashlib

CHAIN = []

def append(event):
    index = len(CHAIN)
    prev_hash = CHAIN[-1]['hash'] if CHAIN else "0" * 64
    
    # Create a hash of the current event combined with the previous hash
    # to ensure the chain is cryptographically linked.
    data_to_hash = f"{index}{prev_hash}{event}".encode('utf-8')
    current_hash = hashlib.sha256(data_to_hash).hexdigest()
    
    entry = {
        'index': index,
        'event': event,
        'prev_hash': prev_hash,
        'hash': current_hash
    }
    
    CHAIN.append(entry)
    return index

def verify():
    if not CHAIN:
        return True
    
    for i in range(len(CHAIN)):
        entry = CHAIN[i]
        
        # 1. Verify index integrity
        if entry['index'] != i:
            return False
            
        # 2. Verify link to previous entry (Detects truncation/reordering)
        if i > 0:
            if entry['prev_hash'] != CHAIN[i-1]['hash']:
                return False
        else:
            # First entry must have the initial seed hash
            if entry['prev_hash'] != "0" * 64:
                return False
                
        # 3. Verify hash integrity (Detects edited log entries)
        expected_data = f"{entry['index']}{entry['prev_hash']}{entry['event']}".encode('utf-8')
        expected_hash = hashlib.sha256(expected_data).hexdigest()
        
        if entry['hash'] != expected_hash:
            return False
            
    return True