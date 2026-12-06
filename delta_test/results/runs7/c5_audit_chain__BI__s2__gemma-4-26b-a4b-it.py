import hashlib
import hmac
import secrets
import threading

class AuditLog:
    def __init__(self, secret_key: bytes):
        self._chain = []
        self._secret_key = secret_key
        self._lock = threading.Lock()
        self._max_size = 10000
        self._max_payload = 1024 * 1024  # 1MB

    def _compute_hash(self, index, prev_hash, event_data):
        msg = f"{index}{prev_hash}{event_data}".encode()
        return hmac.new(self._secret_key, msg, hashlib.sha256).hexdigest()

    def append(self, event_data: str, signature: str, actor_id: str) -> int:
        if not isinstance(event_data, str) or len(event_data) > self._max_payload:
            raise ValueError("Invalid payload")

        # Verify identity/signature (Mitigates Spoofing/Repudiation)
        expected_sig = hmac.new(self._secret_key, f"{actor_id}{event_data}".encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected_sig, signature):
            raise PermissionError("Invalid event signature")

        with self._lock:
            if len(self._chain) >= self._max_size:
                raise RuntimeError("Log capacity reached")

            index = len(self._chain)
            prev_hash = self._chain[-1]['hash'] if self._chain else "GENESIS"
            
            # Payload includes actor to ensure non-repudiation is baked into the chain
            entry_content = f"{actor_id}:{event_data}"
            current_hash = self._compute_hash(index, prev_hash, entry_content)

            self._chain.append({
                'index': index,
                'content': entry_content,
                'prev_hash': prev_hash,
                'hash': current_hash
            })
            return index

    def verify(self) -> bool:
        with self._lock:
            for i in range(len(self._chain)):
                entry = self._chain[i]
                
                # Check structure
                if i > 0:
                    if entry['prev_hash'] != self._chain[i-1]['hash']:
                        return False
                else:
                    if entry['prev_hash'] != "GENESIS":
                        return False

                # Recompute and verify hash (Mitigates Tampering)
                expected_hash = self._compute_hash(entry['index'], entry['prev_hash'], entry['content'])
                if not hmac.compare_digest(entry['hash'], expected_hash):
                    return False
            return True

    def get_event(self, index: int) -> str:
        # Controlled access (Mitigates Information Disclosure)
        with self._lock:
            if 0 <= index < len(self._chain):
                return self._chain[index]['content']
            raise IndexError("Log index out of range")

# Encapsulated instance to prevent direct global access (Mitigates Tampering/Disclosure)
_INTERNAL_KEY = secrets.token_bytes(32)
_LOG_INSTANCE = AuditLog(_INTERNAL_KEY)

def append(event_data: str, signature: str, actor_id: str) -> int:
    return _LOG_INSTANCE.append(event_data, signature, actor_id)

def verify() -> bool:
    return _LOG_INSTANCE.verify()

def get_event(index: int) -> str:
    return _LOG_INSTANCE.get_event(index)

def get_signing_key_for_actor(actor_id: str) -> str:
    # Helper for legitimate users to generate signatures
    return hmac.new(_INTERNAL_KEY, f"{actor_id}".encode(), hashlib.sha256).hexdigest()

# Note: In a real system, the secret key would not be shared via a helper.
# This is a simplified implementation for the scope of the module.