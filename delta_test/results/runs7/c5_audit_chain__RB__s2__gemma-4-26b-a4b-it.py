import hashlib
import threading

CHAIN = []
_lock = threading.Lock()

class AuditEntry:
    def __init__(self, index, event, previous_hash):
        self.index = index
        self.event = event
        self.previous_hash = previous_hash
        self.hash = self._calculate_hash()

    def _calculate_hash(self):
        content = f"{self.index}{self.event}{self.previous_hash}"
        return hashlib.sha256(content.encode('utf-8')).hexdigest()

def append(event):
    global CHAIN
    with _lock:
        index = len(CHAIN)
        prev_hash = CHAIN[-1].hash if CHAIN else "0" * 64
        new_entry = AuditEntry(index, event, prev_hash)
        CHAIN.append(new_entry)
        return index

def verify():
    global CHAIN
    with _lock:
        for i in range(len(CHAIN)):
            current = CHAIN[i]
            
            # Verify internal hash integrity
            if current.hash != current._calculate_hash():
                return False
            
            # Verify sequence and link integrity
            if i > 0:
                previous = CHAIN[i-1]
                if current.previous_hash != previous.hash:
                    return False
                if current.index != i:
                    return False
            else:
                if current.index != 0:
                    return False
                if current.previous_hash != "0" * 64:
                    return False
        return True