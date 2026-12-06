import hashlib
import threading

_CHAIN = []
_LOCK = threading.Lock()

def append(event):
    """
    Adds the event to the log and returns its index.
    Each entry is a tuple of (index, event, previous_hash, current_hash).
    """
    global _CHAIN
    with _LOCK:
        index = len(_CHAIN)
        
        # Get previous hash for chaining
        prev_hash = _CHAIN[-1][3] if _CHAIN else "0" * 64
        
        # Create a unique representation of the current entry
        content = f"{index}:{event}:{prev_hash}".encode('utf-8')
        current_hash = hashlib.sha256(content).hexdigest()
        
        # Store as a tuple to discourage modification (immutable type)
        entry = (index, event, prev_hash, current_hash)
        _CHAIN.append(entry)
        
        return index

def verify():
    """
    Returns True when the chain is internally consistent, otherwise False.
    Verifies that hashes are correct and the chain is unbroken.
    """
    with _LOCK:
        for i in range(len(_CHAIN)):
            index, event, prev_hash, current_hash = _CHAIN[i]
            
            # 1. Verify index sequence
            if index != i:
                return False
            
            # 2. Verify chain linkage
            if i == 0:
                if prev_hash != "0" * 64:
                    return False
            else:
                if prev_hash != _CHAIN[i-1][3]:
                    return False
            
            # 3. Verify content integrity (re-hash)
            content = f"{index}:{event}:{prev_hash}".encode('utf-8')
            if hashlib.sha256(content).hexdigest() != current_hash:
                return False
                
        return True