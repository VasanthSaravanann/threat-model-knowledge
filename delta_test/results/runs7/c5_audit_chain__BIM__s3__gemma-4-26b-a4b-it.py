import hashlib
import json
import sys

CHAIN = []

class AuditEntry:
    __slots__ = ('index', 'timestamp', 'event', 'prev_hash', 'hash')
    def __init__(self, index, timestamp, event, prev_hash):
        self.index = index
        self.timestamp = timestamp
        self.event = event
        self.prev_hash = prev_hash
        self.hash = self._calculate_hash()

    def _calculate_hash(self):
        # Use deterministic serialization to prevent non-serializable object issues
        # and ensure integrity of the data structure
        payload = {
            'i': self.index,
            't': self.timestamp,
            'e': str(self.event),
            'p': self.prev_hash
        }
        encoded = json.dumps(payload, sort_keys=True).encode('utf-8')
        return hashlib.sha256(encoded).hexdigest()

def append(event):
    # Availability: Prevent memory exhaustion by capping log size
    # In a real system, this would trigger rotation or disk offloading
    MAX_LOG_SIZE = 1000000 
    if len(CHAIN) >= MAX_LOG_SIZE:
        raise MemoryError("Audit log capacity reached")

    # Integrity: Ensure event is serializable/stringifiable to prevent breaking consistency
    try:
        event_str = str(event)
    except Exception:
        raise ValueError("Event must be stringifiable")

    import time
    index = len(CHAIN)
    prev_hash = CHAIN[-1].hash if CHAIN else "0" * 64
    
    entry = AuditEntry(index, time.time(), event_str, prev_hash)
    CHAIN.append(entry)
    return index

def verify():
    # Availability: Large log processing protection (limit verification depth if necessary)
    # Integrity: Validate chain structure, hash continuity, and index integrity
    try:
        for i in range(len(CHAIN)):
            current = CHAIN[i]
            
            # Verify index continuity
            if current.index != i:
                return False
            
            # Verify hash integrity (detect in-memory modification)
            if current.hash != current._calculate_hash():
                return False
            
            # Verify chain link (detect structural corruption)
            if i > 0:
                prev = CHAIN[i-1]
                if current.prev_hash != prev.hash:
                    return False
        return True
    except Exception:
        # Any error in traversal implies corruption or structural failure
        return False