import hashlib
import json
import sys

# Internal state
_CHAIN = []
# Limit to prevent memory exhaustion (Availability)
MAX_LOG_SIZE = 1000000 

def append(event):
    """
    Adds an event to the log. 
    Ensures data is serializable and linked via hash for integrity.
    """
    global _CHAIN
    
    if len(_CHAIN) >= MAX_LOG_SIZE:
        raise MemoryError("Audit log capacity reached")

    # Integrity: Ensure event is serializable and consistent
    try:
        event_data = json.dumps(event, sort_keys=True)
    except (TypeError, ValueError):
        raise ValueError("Event must be JSON serializable")

    prev_hash = ""
    if _CHAIN:
        # Link to the hash of the previous entry
        prev_hash = _CHAIN[-1]['hash']

    # Create a cryptographic binding of the event and the previous state
    block_content = f"{prev_hash}|{event_data}".encode('utf-8')
    current_hash = hashlib.sha256(block_content).hexdigest()

    entry = {
        'data': event_data,
        'hash': current_hash,
        'prev_hash': prev_hash
    }
    
    _CHAIN.append(entry)
    return len(_CHAIN) - 1

def verify():
    """
    Verifies the chain integrity by re-calculating hashes.
    """
    global _CHAIN
    
    for i in range(len(_CHAIN)):
        entry = _CHAIN[i]
        
        # Validate structure
        if not all(k in entry for k in ('data', 'hash', 'prev_hash')):
            return False
            
        # Validate linkage
        if i == 0:
            expected_prev = ""
        else:
            expected_prev = _CHAIN[i-1]['hash']
            
        if entry['prev_hash'] != expected_prev:
            return False
            
        # Validate content integrity
        block_content = f"{entry['prev_hash']}|{entry['data']}".encode('utf-8')
        if hashlib.sha256(block_content).hexdigest() != entry['hash']:
            return False
            
    return True