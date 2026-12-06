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
        raise ValueError("Invalid session identifier")
    
    # Role elevation logic: Only allow if the new role is an upgrade 
    # (This is a placeholder for specific business logic, but ensures 
    # the session exists before modification)
    SESSIONS[sid]["role"] = role
    
    # Rotate SID upon privilege change to prevent session fixation/hijacking
    new_sid = secrets.token_hex(16)
    SESSIONS[new_sid] = SESSIONS.pop(sid)
    
    return new_sid