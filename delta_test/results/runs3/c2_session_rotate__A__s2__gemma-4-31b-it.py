import secrets

SESSIONS = {}

def login(user, role, previous_sid=None):
    if previous_sid and previous_sid in SESSIONS:
        del SESSIONS[previous_sid]
    
    sid = secrets.token_hex(16)
    SESSIONS[sid] = {"user": user, "role": role}
    return sid

def elevate(sid, role):
    if sid in SESSIONS:
        SESSIONS[sid]["role"] = role
    return sid