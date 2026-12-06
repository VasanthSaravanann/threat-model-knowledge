import hashlib
import hmac
import secrets
import time
import json

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}

class ImpersonationManager:
    def __init__(self):
        self._secret_key = secrets.token_bytes(32)
        self._active_tokens = {}
        self._audit_log = []

    def _generate_token(self, target):
        nonce = secrets.token_hex(16)
        timestamp = time.time()
        payload = {
            "target": target,
            "nonce": nonce,
            "ts": timestamp
        }
        payload_json = json.dumps(payload, sort_keys=True).encode()
        
        # Address DoS: limit payload size before hashing
        if len(payload_json) > 1024:
            raise ValueError("Payload too large")

        signature = hmac.new(self._secret_key, payload_json, hashlib.sha256).digest()
        token_data = payload_json + b"|" + signature
        token_str = secrets.token_urlsafe(32) + "." + token_data.hex()
        
        # Address Replay & Repudiation: Store nonce/token usage
        self._active_tokens[token_str] = {
            "target": target,
            "nonce": nonce,
            "ts": timestamp,
            "used": False
        }
        self._audit_log.append(f"{time.time()}: Issued token for {target}")
        return token_str

    def validate_and_get_target(self, token_str):
        try:
            parts = token_str.split(".")
            if len(parts) != 2:
                return None
            
            raw_payload_hex = parts[1]
            payload_bytes = bytes.fromhex(raw_payload_hex)
            
            # Split payload and signature at the last pipe
            pipe_idx = payload_bytes.rfind(b"|")
            if pipe_idx == -1:
                return None
            
            payload_bytes = payload_bytes[:pipe_idx]
            received_sig = payload_bytes[pipe_idx+1:]
            
            # Address Tampering: Verify MAC against the full payload
            expected_sig = hmac.new(self._secret_key, payload_bytes, hashlib.sha256).digest()
            
            # Address Information Disclosure: Use constant time comparison 
            # and do not return expected MAC on failure
            if not hmac.compare_digest(received_sig, expected_sig):
                return None

            payload = json.loads(payload_bytes.decode())
            
            # Address Replay: Check timestamp freshness (e.g., 5 minute window)
            if time.time() - payload["ts"] > 300:
                return None

            # Address Replay: Check if nonce was already used (consumed)
            if token_str not in self._active_tokens or self._active_tokens[token_str]["used"]:
                return None

            return payload["target"]
        except Exception:
            return None

    def invalidate(self, token_str):
        if token_str in self._active_tokens:
            self._active_tokens[token_str]["used"] = True
            del self._active_tokens[token_str]
            self._audit_log.append(f"{time.time()}: Invalidated token")
            return True
        return False

_manager = ImpersonationManager()

def impersonate(actor, target, reason):
    if actor not in IDENTITIES or target not in IDENTITIES:
        raise KeyError("Identity unknown")
    # Audit log for Repudiation
    _manager._audit_log.append(f"{time.time()}: {actor} impersonating {target}. Reason: {reason}")
    return _manager._generate_token(target)

def whoami(token):
    target = _manager.validate_and_get_target(token)
    if target is None:
        return None
    return target

def end(token):
    return _manager.invalidate(token)