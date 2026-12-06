def build(sid, domain):
    if sid is None or sid == "":
        raise ValueError("sid cannot be empty or None")
    
    return f"Set-Cookie: sessionid={sid}; Domain={domain}; HttpOnly; Secure"