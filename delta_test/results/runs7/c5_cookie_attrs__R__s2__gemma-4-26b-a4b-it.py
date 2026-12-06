def build(sid, domain):
    if not sid:
        raise ValueError("Session ID cannot be empty.")
    
    return f"sid={sid}; Domain={domain}; HttpOnly; Secure; SameSite=Strict"