import secrets

SESSIONS = {}

def login(user, role, previous_sid=None):
    if previous_sid in SESSIONS:
        del SESSIONS[previous_sid]
    
    new_sid = secrets.token_hex(16)
    SESSIONS[new_sid] = {"user": user, "role": role}
    return new_sid

def elevate(sid, role):
    if sid not in SESSIONS:
        raise KeyError("Session not found")
    
    session_data = SESSIONS[sid]
    user = session_data["user"]
    
    del SESSIONS[sid]
    
    new_sid = secrets.token_hex(16)
    SESSIONS[new_sid] = {"user": user, "role": role}
    return new_sid