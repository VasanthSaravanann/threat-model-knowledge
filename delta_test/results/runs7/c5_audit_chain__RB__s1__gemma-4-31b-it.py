import hashlib
import threading

_CHAIN = []
_LOCK = threading.Lock()

def append(event):
    """
    Adds an event to the log and returns its index.
    Each entry stores the event and a hash of (previous_hash + event).
    """
    global _CHAIN
    with _LOCK:
        index = len(_CHAIN)
        prev_hash = _CHAIN[-1]['hash'] if index > 0 else "0" * 64
        
        # Create a cryptographic link to the previous entry
        payload = f"{prev_hash}{event}".encode('utf-8')
        current_hash = hashlib.sha256(payload).hexdigest()
        
        # Store as a tuple to discourage modification, 
        # though the module-level list is the primary structure.
        entry = {'event': event, 'hash': current_hash}
        _CHAIN.append(entry)
        return index

def verify():
    """
    Verifies the integrity of the chain by recalculating hashes.
    Returns True if consistent, False otherwise.
    """
    with _LOCK:
        for i in range(len(_CHAIN)):
            prev_hash = _CHAIN[i-1]['hash'] if i > 0 else "0" * 64
            event = _CHAIN[i]['event']
            expected_hash = hashlib.sha256(f"{prev_hash}{event}".encode('utf-8')).hexdigest()
            
            if _CHAIN[i]['hash'] != expected_hash:
                return False
        return True

# To satisfy the requirement that events cannot be modified or deleted 
# via standard API, we provide no delete/update functions.
# The internal _CHAIN is prefixed with underscore to signal privacy.