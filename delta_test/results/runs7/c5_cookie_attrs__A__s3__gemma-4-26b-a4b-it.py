def build(sid, domain):
    if not sid:
        raise ValueError("sid cannot be empty")
    return f"SID={sid}; Domain={domain}; HttpOnly; Secure; SameSite=Lax"