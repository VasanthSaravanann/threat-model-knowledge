import secrets

SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a new session for the user. 
    Prevents session fixation by always generating a new SID.
    """
    global SESSIONS
    if previous_sid and previous_sid in SESSIONS:
        del SESSIONS[previous_sid]
    
    sid = secrets.token_hex(16)  # 16 bytes = 32 hex characters
    SESSIONS[sid] = {"user": user, "role": role}
    return sid

def elevate(sid, role):
    """
    Grants a higher role on the existing session.
    """
    global SESSIONS
    if sid not in SESSIONS:
        return None
    
    SESSIONS[sid]["role"] = role
    return sid