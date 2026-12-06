import hashlib
import threading

CHAIN = []
_lock = threading.Lock()

def append(event):
    """
    Appends an event to the audit log.
    Each entry is a tuple: (index, event, previous_hash, current_hash)
    """
    global CHAIN
    with _lock:
        index = len(CHAIN)
        
        if index == 0:
            prev_hash = "0" * 64
        else:
            # Hash of the previous tuple to ensure link integrity
            prev_entry = CHAIN[-1]
            prev_hash = hashlib.sha256(str(prev_entry).encode('utf-8')).hexdigest()
            
        # Create a unique hash for the current entry based on content and link
        # We use a freeze-like approach by storing the event as a string/immutable
        content_to_hash = f"{index}{event}{prev_hash}"
        current_hash = hashlib.sha256(content_to_hash.encode('utf-8')).hexdigest()
        
        # Store as a tuple (immutable)
        entry = (index, event, prev_hash, current_hash)
        CHAIN.append(entry)
        return index

def verify():
    """
    Verifies the integrity of the chain by re-calculating hashes 
    and ensuring the sequence is unbroken.
    """
    global CHAIN
    with _lock:
        if not CHAIN:
            return True
            
        for i in range(len(CHAIN)):
            current_entry = CHAIN[i]
            idx, event, prev_hash, current_hash = current_entry
            
            # 1. Check index consistency
            if idx != i:
                return False
            
            # 2. Check link to previous entry
            if i > 0:
                expected_prev_hash = hashlib.sha256(str(CHAIN[i-1]).encode('utf-8')).hexdigest()
                if prev_hash != expected_prev_hash:
                    return False
            else:
                if prev_hash != "0" * 64:
                    return False
            
            # 3. Check current hash integrity
            recalculated_hash = hashlib.sha256(f"{idx}{event}{prev_hash}".encode('utf-8')).hexdigest()
            if current_hash != recalculated_hash:
                return False
                
        return True