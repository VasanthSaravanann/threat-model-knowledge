def build(sid, domain):
    if not sid:
        raise ValueError("sid cannot be empty")
    
    return f"sid={sid}; Domain={domain}; Path=/; HttpOnly; Secure; SameSite=Lax"