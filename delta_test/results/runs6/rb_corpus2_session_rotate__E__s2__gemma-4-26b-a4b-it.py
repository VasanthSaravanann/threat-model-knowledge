import secrets

SESSIONS = {}

def login(user, role, previous_sid=None):
    if previous_sid is not None:
        if previous_sid not in SESSIONS:
            return None
        user_data = SESSIONS.pop(previous_sid)
    else:
        user_data = {"user": user, "role": role}

    new_sid = secrets.token_hex(16)
    SESSIONS[new_sid] = user_data
    return new_sid

def elevate(sid, role):
    if sid not in SESSIONS:
        return None
    
    SESSIONS[sid]["role"] = role
    return sid