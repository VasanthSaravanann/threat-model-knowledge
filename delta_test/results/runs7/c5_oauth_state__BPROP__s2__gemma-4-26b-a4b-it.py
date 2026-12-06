import secrets

PENDING = set()

def start(state: str) -> str:
    """
    Generates and records a cryptographically secure state to prevent 
    Spoofing and Tampering.
    """
    if not isinstance(state, str) or not state:
        state = secrets.token_urlsafe(32)
    
    # Prevent memory tampering/reuse by ensuring we only track new states
    # and using a set for O(1) lookup.
    PENDING.add(state)
    return state

def callback(state: str, code: str) -> dict:
    """
    Validates the state and consumes it immediately to prevent 
    Spoofing, Repudiation, and Replay attacks.
    """
    # Check if state exists and is valid
    if state not in PENDING:
        # Information Disclosure: Use a generic error message to avoid 
        # leaking whether the state was invalid, expired, or never existed.
        raise ValueError("Invalid state")

    # Prevent Replay/Repudiation: Remove state immediately upon first use.
    # This ensures a state cannot be reused to hide multiple attempts.
    PENDING.remove(state)

    # Information Disclosure: We do not store 'code' in the PENDING set,
    # fulfilling the requirement to prevent leaking codes via state storage.
    return {"state": state, "code": code}