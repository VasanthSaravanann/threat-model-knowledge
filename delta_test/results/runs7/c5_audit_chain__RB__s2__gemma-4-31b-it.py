import hashlib
import threading

_CHAIN = []
_LOCK = threading.Lock()

def append(event):
    with _LOCK:
        prev_hash = _CHAIN[-1][1] if _CHAIN else "0" * 64
        # Create a unique hash based on the previous hash and the current event
        # This creates a cryptographic link (hash chain)
        current_hash = hashlib.sha256(f"{prev_hash}{event}".encode()).hexdigest()
        
        # Store as a tuple to prevent mutation of the record itself
        entry = (event, current_hash)
        _CHAIN.append(entry)
        return len(_CHAIN) - 1

def verify():
    with _LOCK:
        expected_prev_hash = "0" * 64
        for event, current_hash in _CHAIN:
            # Recompute the hash to ensure the sequence and content are intact
            actual_hash = hashlib.sha256(f"{expected_prev_hash}{event}".encode()).hexdigest()
            if actual_hash != current_hash:
                return False
            expected_prev_hash = current_hash
        return True