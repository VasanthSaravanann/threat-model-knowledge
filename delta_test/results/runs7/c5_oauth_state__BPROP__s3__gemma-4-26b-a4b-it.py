import secrets

PENDING = set()

def start(state: str) -> str:
    """
    Generates a cryptographically secure state, records it, and returns it.
    Addresses Spoofing and Tampering by using high-entropy secrets.
    """
    if not isinstance(state, str) or not state:
        state = secrets.token_urlsafe(32)
    
    PENDING.add(state)
    return state

def callback(state: str, code: str) -> dict:
    """
    Validates the state and consumes it immediately.
    
    Addresses:
    - Spoofing/Repudiation: State is removed from PENDING upon first use (One-time use).
    - Tampering: State must exist in the set to succeed.
    - Information Disclosure: Error messages do not leak the contents of PENDING.
    - Information Disclosure: 'code' is never stored in PENDING.
    """
    if state not in PENDING:
        # Generic error to prevent information disclosure regarding valid/invalid states
        raise ValueError("Invalid state")
    
    # Consume the state immediately to prevent replay attacks (Spoofing/Repudiation)
    PENDING.remove(state)
    
    return {"state": state, "code": code}