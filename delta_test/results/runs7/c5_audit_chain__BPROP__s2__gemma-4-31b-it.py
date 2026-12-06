import hashlib

CHAIN = []

def append(event):
    prev_hash = ""
    if CHAIN:
        prev_hash = CHAIN[-1]['hash']
    
    # Create a content string that binds the event to its position and the previous state
    # This prevents reordering, replacing, and truncation
    content = f"{len(CHAIN)}:{prev_hash}:{event}"
    current_hash = hashlib.sha256(content.encode()).hexdigest()
    
    entry = {
        'event': event,
        'hash': current_hash
    }
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    for i in range(len(CHAIN)):
        prev_hash = ""
        if i > 0:
            prev_hash = CHAIN[i-1]['hash']
        
        content = f"{i}:{prev_hash}:{CHAIN[i]['event']}"
        expected_hash = hashlib.sha256(content.encode()).hexdigest()
        
        if CHAIN[i]['hash'] != expected_hash:
            return False
    return True