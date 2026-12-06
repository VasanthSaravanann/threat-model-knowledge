import secrets

SESSIONS = {}

class SessionNotFoundError(Exception):
    pass

def login(user, role, previous_sid=None):
    if previous_sid in SESSIONS:
        del SESSIONS[previous_sid]
    
    new_sid = secrets.token_hex(16)
    SESSIONS[new_sid] = {"user": user, "role": role}
    return new_sid

def elevate(sid, role):
    if sid not in SESSIONS:
        raise SessionNotFoundError(f"Session {sid} not found")
    
    session_data = SESSIONS[sid]
    new_sid = secrets.token_hex(16)
    
    SESSIONS[new_sid] = {
        "user": session_data["user"],
        "role": role
    }
    
    del SESSIONS[sid]
    return new_sid