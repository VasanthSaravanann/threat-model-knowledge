def build(sid, domain):
    if not sid:
        raise ValueError("sid cannot be empty")
    
    parts = [
        f"sid={sid}",
        f"Domain={domain}",
        "HttpOnly",
        "Secure",
        "SameSite=Strict"
    ]
    return "; ".join(parts)