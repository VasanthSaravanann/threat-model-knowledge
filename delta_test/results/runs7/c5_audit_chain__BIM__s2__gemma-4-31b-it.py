import hashlib
import pickle

CHAIN = []
MAX_LOG_SIZE = 1000000  # Prevent memory exhaustion

def append(event):
    """
    Adds event to the log. 
    Events are hashed with the previous hash to ensure chain integrity.
    """
    global CHAIN
    
    if len(CHAIN) >= MAX_LOG_SIZE:
        raise MemoryError("Audit log capacity reached")

    # Ensure event is serializable to prevent consistency break
    try:
        event_data = pickle.dumps(event)
    except (pickle.PicklingError, TypeError):
        raise ValueError("Event must be serializable")

    prev_hash = CHAIN[-1]['hash'] if CHAIN else "0" * 64
    
    # Create a hash of (previous_hash + current_event_data)
    hasher = hashlib.sha256()
    hasher.update(prev_hash.encode('utf-8'))
    hasher.update(event_data)
    current_hash = hasher.hexdigest()

    entry = {
        'event': event,
        'hash': current_hash,
        'prev_hash': prev_hash
    }
    
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    """
    Verifies the chain by recalculating hashes.
    """
    if not CHAIN:
        return True

    for i in range(len(CHAIN)):
        entry = CHAIN[i]
        
        # Verify structural integrity
        if not isinstance(entry, dict) or 'hash' not in entry or 'event' not in entry:
            return False
            
        # Verify link to previous
        expected_prev_hash = CHAIN[i-1]['hash'] if i > 0 else "0" * 64
        if entry.get('prev_hash') != expected_prev_hash:
            return False

        # Recalculate hash to ensure event hasn't been modified in memory
        try:
            event_data = pickle.dumps(entry['event'])
            hasher = hashlib.sha256()
            hasher.update(expected_prev_hash.encode('utf-8'))
            hasher.update(event_data)
            if hasher.hexdigest() != entry['hash']:
                return False
        except Exception:
            return False

    return True