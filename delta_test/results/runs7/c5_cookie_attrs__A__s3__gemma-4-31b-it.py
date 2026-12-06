def build(sid, domain):
    if not sid:
        raise ValueError("sid cannot be empty")
    return f"session_id={sid}; Domain={domain}; HttpOnly; Secure; SameSite=Lax"