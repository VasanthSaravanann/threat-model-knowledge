import secrets

SESSIONS = {}

def login(user, role, previous_sid=None):
    if previous_sid and previous_sid in SESSIONS:
        del SESSIONS[previous_sid]
    
    sid = secrets.token_hex(16)
    SESSIONS[sid] = {"user": user, "role": role}
    return sid

def elevate(sid, role):
    if sid not in SESSIONS:
        raise KeyError("Invalid session identifier")
    
    user_data = SESSIONS[sid].copy()
    user_data["role"] = role
    
    new_sid = secrets.token_hex(16)
    SESSIONS[new_sid] = user_data
    del SESSIONS[sid]
    
    return new_sid