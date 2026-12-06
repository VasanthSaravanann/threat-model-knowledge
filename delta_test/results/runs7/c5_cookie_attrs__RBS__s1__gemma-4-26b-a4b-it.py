def build(sid, domain):
    if sid is None or sid == "":
        raise ValueError("sid cannot be None or empty")
    
    return f"Set-Cookie: sid={sid}; Domain={domain}; HttpOnly; Secure"