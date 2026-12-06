def build(sid, domain):
    if not sid:
        raise ValueError("sid cannot be empty")
    return f"Set-Cookie: sid={sid}; Domain={domain}; HttpOnly; Secure; SameSite=Lax"