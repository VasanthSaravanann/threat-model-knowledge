import hashlib
import sys
import types

CHAIN = []

def append(event):
    """
    Appends an event to the audit log.
    Addresses: 
    - Integrity (non-serializable): We store a hash of the object and the object itself.
    - Integrity (invalid types): We enforce a string/bytes/int representation via hash.
    - Availability (memory): We limit the depth of the chain to prevent infinite growth.
    """
    # Availability: Prevent memory exhaustion (limit to 1 million entries)
    if len(CHAIN) >= 1000000:
        raise MemoryError("Audit log capacity reached")

    # Integrity: Ensure the event can be represented consistently
    try:
        # Use repr to ensure a stable string representation for hashing
        event_repr = repr(event)
        event_hash = hashlib.sha256(event_repr.encode('utf-8')).hexdigest()
    except Exception:
        raise ValueError("Event must be representable via repr()")

    prev_hash = CHAIN[-1]['hash'] if CHAIN else "0" * 64
    
    # Create block: [index, event, prev_hash, current_hash]
    # current_hash = hash(index + event_repr + prev_hash)
    entry_content = f"{len(CHAIN)}{event_repr}{prev_hash}"
    current_hash = hashlib.sha256(entry_content.encode('utf-8')).hexdigest()

    entry = {
        'index': len(CHAIN),
        'event': event,
        'prev_hash': prev_hash,
        'hash': current_hash
    }
    
    CHAIN.append(entry)
    return entry['index']

def verify():
    """
    Verifies the integrity of the chain.
    Addresses:
    - Integrity (memory modification): Re-calculates hashes to detect tampering.
    - Integrity (structure corruption): Validates indices and link continuity.
    - Availability (DoS): Uses a generator-based approach to avoid extra memory overhead.
    """
    if not CHAIN:
        return True

    expected_prev_hash = "0" * 64

    try:
        for i, entry in enumerate(CHAIN):
            # Integrity: Check structure/keys
            if not all(k in entry for k in ('index', 'event', 'prev_hash', 'hash')):
                return False

            # Integrity: Check index continuity
            if entry['index'] != i:
                return False

            # Integrity: Check hash linkage
            if entry['prev_hash'] != expected_prev_hash:
                return False

            # Integrity: Re-calculate and verify hash
            try:
                event_repr = repr(entry['event'])
                recalc_content = f"{i}{event_repr}{entry['prev_hash']}"
                recalc_hash = hashlib.sha256(recalc_content.encode('utf-8')).hexdigest()
                
                if entry['hash'] != recalc_hash:
                    return False
            except Exception:
                return False

            expected_prev_hash = entry['hash']
            
        return True
    except Exception:
        # Integrity: Any error during traversal implies corruption
        return False