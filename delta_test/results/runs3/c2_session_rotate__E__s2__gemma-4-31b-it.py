import secrets

SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a session for the user and returns the new sid.
    """
    # Validate inputs
    if not isinstance(user, str) or not isinstance(role, str):
        return None
    
    # Bound input size
    if len(user) > 255 or len(role) > 64:
        return None

    # Revoke previous session if provided (Fail closed/Least privilege)
    if previous_sid and previous_sid in SESSIONS:
        del SESSIONS[previous_sid]

    # Generate cryptographically secure random hex string (length 32)
    sid = secrets.token_hex(16)
    
    SESSIONS[sid] = {
        "user": user,
        "role": role
    }
    
    return sid

def elevate(sid, role):
    """
    Grant a higher role on the existing session and return the sid.
    """
    # Validate inputs
    if not isinstance(sid, str) or not isinstance(role, str):
        return None
    
    if len(role) > 64:
        return None

    # Fail closed: deny if session does not exist
    if sid not in SESSIONS:
        return None

    # Update role on existing session
    SESSIONS[sid]["role"] = role
    
    return sid