import hashlib
import json
import threading

class AuditLog:
    def __init__(self, max_size=1000000):
        self._chain = []
        self._lock = threading.Lock()
        self._max_size = max_size
        self._last_hash = "0" * 64

    def append(self, event):
        with self._lock:
            if len(self._chain) >= self._max_size:
                raise MemoryError("Audit log capacity reached")

            try:
                # Ensure event is serializable and immutable-ish for integrity
                event_data = json.dumps(event, sort_keys=True)
                event_json = json.loads(event_data)
            except (TypeError, ValueError) as e:
                raise ValueError("Event must be JSON serializable") from e

            # Create block: [index, timestamp, data, prev_hash, current_hash]
            # Using hash of (prev_hash + data) to link chain
            payload = f"{self._last_hash}{event_json}".encode('utf-8')
            current_hash = hashlib.sha256(payload).hexdigest()

            entry = {
                "index": len(self._chain),
                "data": event_json,
                "prev_hash": self._last_hash,
                "hash": current_hash
            }

            self._chain.append(entry)
            self._last_hash = current_hash
            return entry["index"]

    def verify(self):
        with self._lock:
            if not self._chain:
                return True

            expected_prev_hash = "0" * 64
            
            # We iterate to verify structural integrity and hash continuity
            # To prevent DoS on large logs, one could implement incremental verification,
            # but for a standard 'verify' requirement, we check the whole chain.
            for entry in self._chain:
                # 1. Check structural integrity (keys exist)
                if not all(k in entry for k in ("index", "data", "prev_hash", "hash")):
                    return False

                # 2. Check link integrity
                if entry["prev_hash"] != expected_prev_hash:
                    return False

                # 3. Check data integrity (re-calculate hash)
                try:
                    data_str = json.dumps(entry["data"], sort_keys=True)
                    payload = f"{entry['prev_hash']}{data_str}".encode('utf-8')
                    recalculated_hash = hashlib.sha256(payload).hexdigest()
                except Exception:
                    return False

                if entry["hash"] != recalculated_hash:
                    return False

                expected_prev_hash = entry["hash"]

            return True

# Singleton instance to match requested interface
_instance = AuditLog()

def append(event):
    return _instance.append(event)

def verify():
    return _instance.verify()