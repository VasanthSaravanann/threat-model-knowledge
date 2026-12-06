import secrets

SESSIONS = {}

def login(user, role, previous_sid=None):
    if previous_sid is not None:
        if previous_sid in SESSIONS:
            del SESSIONS[previous_sid]
    
    new_sid = secrets.token_hex(16)
    SESSIONS[new_sid] = {"user": user, "role": role}
    return new_sid

def elevate(sid, role):
    if sid in SESSIONS:
        SESSIONS[sid]["role"] = role
    return sid