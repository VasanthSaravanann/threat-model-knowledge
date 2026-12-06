import hashlib
import hmac
import os

_SECRET_KEY = os.urandom(32)
_CHAIN = []
_MAX_EVENT_SIZE = 1024 * 1024  # 1MB limit to mitigate DoS

def append(event):
    """
    Adds event to log. 
    To mitigate spoofing/repudiation, the event should be a signed object 
    or the caller must be authenticated by the application layer.
    """
    if not isinstance(event, (str, bytes)):
        raise TypeError("Event must be string or bytes")
    
    data = event if isinstance(event, bytes) else event.encode('utf-8')
    
    if len(data) > _MAX_EVENT_SIZE:
        raise ValueError("Event payload exceeds maximum allowed size")

    prev_hash = _CHAIN[-1]['hash'] if _CHAIN else b'0' * 32
    
    # Create a cryptographic link to prevent tampering
    # Hash = HMAC(key, prev_hash + current_data)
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
    Returns True if the chain is internally consistent, otherwise False.
    """
    expected_prev_hash = b'0' * 32
    
    for entry in _CHAIN:
        # Recompute hash to verify no tampering occurred
        actual_hash = hmac.new(_SECRET_KEY, expected_prev_hash + entry['data'], hashlib.sha256).digest()
        
        if not hmac.compare_digest(actual_hash, entry['hash']):
            return False
        
        expected_prev_hash = entry['hash']
        
    return True

def get_logs():
    """
    Returns a copy of the logs to prevent direct mutation of the internal list
    and mitigate direct Information Disclosure of the list object.
    """
    return [entry.copy() for entry in _CHAIN]