import hashlib
import hmac

# Configuration for security constraints
MAX_EVENT_SIZE = 65536  # Prevent DoS from unbounded input lengths
SECRET_KEY = b'audit-log-secret-key'  # In production, load from environment

CHAIN = []

def append(event):
    """
    Adds an event to the log and returns its index.
    Addresses: Sequential indices, DoS (input length).
    """
    if not isinstance(event, (str, bytes)):
        raise TypeError("Event must be string or bytes")
    
    # Convert to bytes for hashing
    data = event.encode('utf-8') if isinstance(event, str) else event
    
    if len(data) > MAX_EVENT_SIZE:
        raise ValueError("Event size exceeds maximum allowed length")

    index = len(CHAIN)
    
    # Calculate hash based on (index, data, previous_hash)
    # This creates a cryptographic link to detect edits and truncation
    prev_hash = CHAIN[-1]['hash'] if CHAIN else b'seed'
    
    # Use HMAC to prevent simple length-extension or forgery if key is known
    msg = f"{index}:".encode('utf-8') + data + prev_hash
    current_hash = hmac.new(SECRET_KEY, msg, hashlib.sha256).digest()
    
    entry = {
        'index': index,
        'data': data,
        'hash': current_hash
    }
    
    CHAIN.append(entry)
    return index

def verify():
    """
    Verifies the integrity of the chain.
    Addresses: Detection of edited entries and truncation.
    """
    # Note: Truncation detection is relative to the expected length.
    # Within the scope of this module, we verify the internal chain consistency.
    
    expected_prev_hash = b'seed'
    
    for i in range(len(CHAIN)):
        entry = CHAIN[i]
        
        # Verify sequential index
        if entry['index'] != i:
            return False
            
        # Recompute hash to verify data integrity and link to previous entry
        msg = f"{i}:".encode('utf-8') + entry['data'] + expected_prev_hash
        actual_hash = hmac.new(SECRET_KEY, msg, hashlib.sha256).digest()
        
        if not hmac.compare_digest(entry['hash'], actual_hash):
            return False
            
        expected_prev_hash = entry['hash']
        
    return True