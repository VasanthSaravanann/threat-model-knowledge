import hashlib

CHAIN = []

def append(event):
    prev_hash = CHAIN[-1]['hash'] if CHAIN else "0" * 64
    event_data = str(event).encode('utf-8')
    combined = prev_hash.encode('utf-8') + event_data
    current_hash = hashlib.sha256(combined).hexdigest()
    
    entry = {
        'event': event,
        'prev_hash': prev_hash,
        'hash': current_hash
    }
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    for i in range(len(CHAIN)):
        current = CHAIN[i]
        
        # Check internal hash consistency
        prev_hash_in_entry = current['prev_hash']
        event_data = str(current['event']).encode('utf-8')
        recalculated_combined = prev_hash_in_entry.encode('utf-8') + event_data
        recalculated_hash = hashlib.sha256(recalculated_combined).hexdigest()
        
        if current['hash'] != recalculated_hash:
            return False
            
        # Check link to previous block
        if i > 0:
            prev = CHAIN[i-1]
            if current['prev_hash'] != prev['hash']:
                return False
        else:
            if current['prev_hash'] != "0" * 64:
                return False
                
    return True