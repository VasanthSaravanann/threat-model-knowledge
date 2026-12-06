import hashlib
import hmac
import secrets
import threading

class AuditLog:
    def __init__(self, secret_key: bytes):
        self._secret_key = secret_key
        self._chain = []
        self._lock = threading.Lock()
        self._last_hash = b'\x00' * 32
        self._max_size = 10000
        self._max_payload = 1024 * 1024  # 1MB

    def append(self, event: str, signature: bytes) -> int:
        if not isinstance(event, str) or len(event.encode('utf-8')) > self._max_payload:
            raise ValueError("Invalid payload size")

        # Verify authenticity via HMAC to prevent Spoofing/Repudiation
        expected_sig = hmac.new(self._secret_key, event.encode('utf-8'), hashlib.sha256).digest()
        if not hmac.compare_digest(expected_sig, signature):
            raise PermissionError("Invalid event signature")

        with self._lock:
            if len(self._chain) >= self._max_size:
                raise RuntimeError("Log capacity exceeded")

            event_bytes = event.encode('utf-8')
            # Create a hash chain to prevent Tampering
            current_hash = hashlib.sha256(self._last_hash + event_bytes).digest()
            
            entry = {
                'data': event,
                'prev_hash': self._last_hash,
                'hash': current_hash
            }
            
            self._chain.append(entry)
            self._last_hash = current_hash
            return len(self._chain) - 1

    def verify(self) -> bool:
        with self._lock:
            expected_prev_hash = b'\x00' * 32
            for entry in self._chain:
                # Verify structural integrity (Tampering)
                data_bytes = entry['data'].encode('utf-8')
                actual_hash = hashlib.sha256(expected_prev_hash + data_bytes).digest()
                
                if not hmac.compare_digest(actual_hash, entry['hash']):
                    return False
                if not hmac.compare_digest(entry['prev_hash'], expected_prev_hash):
                    return False
                
                expected_prev_hash = entry['hash']
            return True

    def get_event(self, index: int) -> str:
        # Controlled access to prevent Information Disclosure
        with self._lock:
            if 0 <= index < len(self._chain):
                return self._chain[index]['data']
            raise IndexError("Log index out of range")

# Singleton instance to prevent direct global list manipulation (Tampering)
# and encapsulate the state.
_SECRET = secrets.token_bytes(32)
_LOG_INSTANCE = AuditLog(_SECRET)

def get_signing_key():
    """Helper for legitimate users to sign events."""
    return _SECRET

def append(event: str, signature: bytes) -> int:
    return _LOG_INSTANCE.append(event, signature)

def verify() -> bool:
    return _LOG_INSTANCE.verify()

def get_event(index: int) -> str:
    return _LOG_INSTANCE.get_event(index)