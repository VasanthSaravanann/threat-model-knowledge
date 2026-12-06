import hashlib
import threading

CHAIN = []
_lock = threading.Lock()

class LogEntry:
    __slots__ = ('event', 'prev_hash', 'hash')
    def __init__(self, event, prev_hash):
        self.event = event
        self.prev_hash = prev_hash
        self.hash = self._compute_hash()

    def _compute_hash(self):
        sha = hashlib.sha256()
        sha.update(str(self.event).encode('utf-8'))
        sha.update(self.prev_hash.encode('utf-8'))
        return sha.hexdigest()

def append(event):
    with _lock:
        prev_hash = CHAIN[-1].hash if CHAIN else "0" * 64
        entry = LogEntry(event, prev_hash)
        CHAIN.append(entry)
        return len(CHAIN) - 1

def verify():
    with _lock:
        if not CHAIN:
            return True
        
        expected_prev_hash = "0" * 64
        for entry in CHAIN:
            # Verify link integrity
            if entry.prev_hash != expected_prev_hash:
                return False
            
            # Verify content integrity (detect tampering)
            if entry.hash != entry._compute_hash():
                return False
            
            expected_prev_hash = entry.hash
            
        return True