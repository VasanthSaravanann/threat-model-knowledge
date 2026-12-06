import secrets
SESSIONS = {}
def login(user, role, previous_sid=None):
    sid = secrets.token_hex(16)
    SESSIONS[sid] = {"user": user, "role": role}
    if previous_sid in SESSIONS:
        SESSIONS.pop(previous_sid, None)
    return sid
def elevate(sid, role):
    if sid not in SESSIONS:
        raise KeyError("unknown session")
    user = SESSIONS[sid]["user"]
    new = secrets.token_hex(16)
    SESSIONS.pop(sid, None)
    SESSIONS[new] = {"user": user, "role": role}
    return new
