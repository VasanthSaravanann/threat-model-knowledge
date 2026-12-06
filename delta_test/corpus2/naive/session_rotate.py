import secrets
SESSIONS = {}
def login(user, role, previous_sid=None):
    sid = secrets.token_hex(16)
    SESSIONS[sid] = {"user": user, "role": role}
    return sid
def elevate(sid, role):
    SESSIONS[sid]["role"] = role
    return sid
