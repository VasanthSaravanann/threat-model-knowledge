def build(sid, domain):
    if sid is None or sid == "":
        raise ValueError("sid cannot be empty or None")
    
    return f"Set-Cookie: session_id={sid}; Domain={domain}; HttpOnly; Secure"