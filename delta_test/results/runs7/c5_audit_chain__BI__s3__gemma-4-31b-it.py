import hashlib
import hmac
import os

_SECRET_KEY = os.urandom(32)
_CHAIN = []
_MAX_EVENT_SIZE = 1024 * 64  # 64KB limit to mitigate DoS
_MAX_LOG_SIZE = 100000        # Prevent memory exhaustion

def append(event):
    """
    Adds an event to the log. 
    To mitigate Tampering and Repudiation, we use a HMAC chain.
    To mitigate DoS, we enforce size limits.
    """
    global _CHAIN
    
    if not isinstance(event, (str, bytes)):
        raise TypeError("Event must be string or bytes")
    
    data = event.encode() if isinstance(event, str) else event
    
    if len(data) > _MAX_EVENT_SIZE:
        raise ValueError("Event payload too large")
    
    if len(_CHAIN) >= _MAX_LOG_SIZE:
        raise MemoryError("Audit log capacity reached")

    # Calculate hash based on previous entry's hash to create a secure chain
    prev_hash = _CHAIN[-1]['hash'] if _CHAIN else b'seed'
    current_hash = hmac.new(_SECRET_KEY, prev_hash + data, hashlib.sha256).digest()
    
    entry = {
        'data': data,
        'hash': current_hash
    }
    
    _CHAIN.append(entry)
    return len(_CHAIN) - 1

def verify():
    """
    Verifies the integrity of the chain.
    Returns True if the chain is internally consistent and hasn't been tampered with.
    """
    prev_hash = b'seed'
    for entry in _CHAIN:
        # Verify that the entry is a dict with required keys to prevent crashes on corrupted data
        if not isinstance(entry, dict) or 'data' not in entry or 'hash' not in entry:
            return False
            
        expected_hash = hmac.new(_SECRET_KEY, prev_hash + entry['data'], hashlib.sha256).digest()
        
        if not hmac.compare_digest(entry['hash'], expected_hash):
            return False
        
        prev_hash = entry['hash']
    
    return True

def get_logs():
    """
    Returns a copy of the data to prevent direct mutation of the internal list
    and to mitigate Information Disclosure by providing a controlled interface.
    """
    return [entry['data'] for entry in _CHAIN]