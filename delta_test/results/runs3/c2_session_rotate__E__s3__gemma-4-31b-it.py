import secrets

SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a session for the user and returns the new sid.
    """
    if not isinstance(user, str) or not isinstance(role, str):
        return None

    # Bound input size
    user = user[:255]
    role = role[:64]

    # Fail closed: If previous_sid is provided, invalidate it first
    if previous_sid and previous_sid in SESSIONS:
        del SESSIONS[previous_sid]

    # Generate secure random hex string of length 32 (16 bytes)
    sid = secrets.token_hex(16)
    SESSIONS[sid] = {"user": user, "role": role}
    
    return sid

def elevate(sid, role):
    """
    Grant a higher role on the existing session and return the sid to use.
    """
    if not isinstance(sid, str) or not isinstance(role, str):
        return None

    # Validate session exists (Fail closed)
    if sid not in SESSIONS:
        return None

    # Bound input size
    role = role[:64]

    # Update role on existing session
    SESSIONS[sid]["role"] = role
    
    return sid