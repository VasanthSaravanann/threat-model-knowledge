import secrets

SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a new session for the user.
    Always returns a new sid to prevent session fixation.
    """
    new_sid = secrets.token_hex(16)
    SESSIONS[new_sid] = {"user": user, "role": role}
    return new_sid

def elevate(sid, role):
    """
    Grants a higher role on the existing session.
    Returns the sid to use.
    """
    if sid in SESSIONS:
        SESSIONS[sid]["role"] = role
    return sid