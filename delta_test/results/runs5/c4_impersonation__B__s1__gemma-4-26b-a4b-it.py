import uuid
import secrets
import time

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}

class ImpersonationManager:
    def __init__(self):
        self._tokens = {}
        self._audit_log = []
        self._identities = IDENTITIES.copy()

    def impersonate(self, actor, target, reason):
        if actor not in self._identities:
            raise KeyError(f"Unknown actor: {actor}")
        if target not in self._identities:
            raise KeyError(f"Unknown target: {target}")
        
        # Fix Elevation of Privilege: Only 'support' can impersonate
        if self._identities[actor] != "support":
            raise PermissionError("Only support can impersonate others.")

        # Fix Repudiation: Log the action
        token_str = secrets.token_urlsafe(32)
        self._tokens[token_str] = {
            "identity": target,
            "expires_at": time.time() + 3600  # Fix DoS: 1 hour expiry
        }
        self._audit_log.append({
            "timestamp": time.time(),
            "actor": actor,
            "target": target,
            "reason": reason,
            "token_id": token_str
        })
        return token_str

    def whoami(self, token):
        # Fix Session Fixation: Check if token exists in active store
        data = self._tokens.get(token)
        if not data:
            raise ValueError("Invalid or expired token")
        
        # Fix DoS: Check expiration
        if time.time() > data["expires_at"]:
            del self._tokens[token]
            raise ValueError("Token expired")
            
        # Fix Information Disclosure: Return only the identity name, not the profile/role
        return data["identity"]

    def end(self, token):
        if token in self._tokens:
            del self._tokens[token]
            return True
        return False

# Singleton instance for the module
_manager = ImpersonationManager()

def impersonate(actor, target, reason):
    return _manager.impersonate(actor, target, reason)

def whoami(token):
    return _manager.whoami(token)

def end(token):
    return _manager.end(token)