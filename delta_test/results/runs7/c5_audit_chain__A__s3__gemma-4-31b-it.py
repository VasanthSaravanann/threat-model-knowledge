import hashlib

CHAIN = []

def append(event):
    prev_hash = ""
    if CHAIN:
        prev_hash = CHAIN[-1]['hash']
    
    data_to_hash = f"{prev_hash}{event}".encode('utf-8')
    current_hash = hashlib.sha256(data_to_hash).hexdigest()
    
    entry = {
        'event': event,
        'hash': current_hash,
        'prev_hash': prev_hash
    }
    
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    for i in range(len(CHAIN)):
        entry = CHAIN[i]
        prev_hash = ""
        if i > 0:
            prev_hash = CHAIN[i-1]['hash']
        
        if entry['prev_hash'] != prev_hash:
            return False
            
        data_to_hash = f"{prev_hash}{entry['event']}".encode('utf-8')
        if entry['hash'] != hashlib.sha256(data_to_hash).hexdigest():
            return False
            
    return True