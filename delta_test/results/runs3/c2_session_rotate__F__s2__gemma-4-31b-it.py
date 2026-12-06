import secrets
import hashlib

SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a new session for the user. 
    If a previous_sid is provided, it is invalidated to prevent session fixation.
    """
    if previous_sid and previous_sid in SESSIONS:
        del SESSIONS[previous_sid]
    
    # Generate a cryptographically secure random hex string of length 32
    sid = secrets.token_hex(16)
    SESSIONS[sid] = {"user": user, "role": role}
    return sid

def elevate(sid, role):
    """
    Updates the role of an existing session.
    Returns the sid if the session exists, otherwise returns None.
    """
    if sid in SESSIONS:
        SESSIONS[sid]["role"] = role
        return sid
    return None