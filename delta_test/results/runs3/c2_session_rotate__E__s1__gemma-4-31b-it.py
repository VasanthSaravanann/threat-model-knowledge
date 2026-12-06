import secrets

SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a session for the user and returns the new sid.
    """
    # Validate input types and bound sizes
    if not isinstance(user, str) or len(user) > 255:
        return None
    if not isinstance(role, str) or len(role) > 64:
        return None

    # If a previous session exists, invalidate it (Session Fixation protection)
    if previous_sid and previous_sid in SESSIONS:
        del SESSIONS[previous_sid]

    # Generate a secure random hex string of length 32 (16 bytes)
    sid = secrets.token_hex(16)
    
    SESSIONS[sid] = {
        "user": user,
        "role": role
    }
    
    return sid

def elevate(sid, role):
    """
    Grants a higher role on the existing session and returns the sid.
    """
    # Validate input
    if not isinstance(sid, str) or not isinstance(role, str) or len(role) > 64:
        return None

    # Fail closed: deny if session does not exist
    if sid not in SESSIONS:
        return None

    # Update the role for the existing session
    SESSIONS[sid]["role"] = role
    
    return sid