import hashlib
import hmac
import secrets
import threading
import time

class AuditLog:
    def __init__(self, secret_key: bytes):
        self._chain = []
        self._secret_key = secret_key
        self._lock = threading.Lock()
        self._max_entries = 100000
        self._max_payload_size = 1024 * 1024  # 1MB

    def _compute_hash(self, index, prev_hash, payload):
        msg = f"{index}{prev_hash.hex()}{payload}".encode()
        return hmac.new(self._secret_key, msg, hashlib.sha256).digest()

    def append(self, event_bytes: bytes, signature: bytes) -> int:
        """
        Appends an event. 
        Requires event_bytes and a signature (HMAC) to prevent Spoofing/Repudiation.
        """
        if not isinstance(event_bytes, bytes) or len(event_bytes) > self._max_payload_size:
            raise ValueError("Invalid payload size")

        # Verify signature to prevent Spoofing/Repudiation
        expected_sig = hmac.new(self._secret_key, event_bytes, hashlib.sha256).digest()
        if not hmac.compare_digest(expected_sig, signature):
            raise PermissionError("Invalid event signature")

        with self._lock:
            if len(self._chain) >= self._max_entries:
                raise RuntimeError("Log capacity reached (DoS protection)")

            index = len(self._chain)
            prev_hash = self._chain[-1][3] if self._chain else b'\x00' * 32
            
            current_hash = self._compute_hash(index, prev_hash, event_bytes)
            
            # Store as tuple (index, payload, signature, hash)
            # Internal list is private to prevent Tampering/Information Disclosure
            self._chain.append((index, event_bytes, signature, current_hash))
            return index

    def verify(self) -> bool:
        """
        Verifies chain integrity and cryptographic consistency.
        """
        with self._lock:
            if not self._chain:
                return True

            prev_hash = b'\x00' * 32
            for i, (idx, payload, sig, h) in enumerate(self._chain):
                # 1. Check index continuity
                if idx != i:
                    return False
                
                # 2. Check signature integrity (Repudiation/Spoofing)
                expected_sig = hmac.new(self._secret_key, payload, hashlib.sha256).digest()
                if not hmac.compare_digest(expected_sig, sig):
                    return False

                # 3. Check Hash Chain (Tampering)
                actual_hash = self._compute_hash(idx, prev_hash, payload)
                if not hmac.compare_digest(actual_hash, h):
                    return False
                
                prev_hash = h
            return True

    def get_event(self, index: int) -> bytes:
        """Controlled access to prevent Information Disclosure."""
        with self._lock:
            if 0 <= index < len(self._chain):
                return self._chain[index][1]
            raise IndexError("Event not found")

# Singleton instance to mimic the requested structure while securing the global state
_KEY = secrets.token_bytes(32)
_LOG = AuditLog(_KEY)

def append(event_bytes: bytes, signature: bytes) -> int:
    return _LOG.append(event_bytes, signature)

def verify() -> bool:
    return _LOG.verify()

def get_signature(event_bytes: bytes) -> bytes:
    """Utility for legitimate users to sign events."""
    return hmac.new(_KEY, event_bytes, hashlib.sha256).digest()