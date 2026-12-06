def build(sid, domain):
    if not sid:
        raise ValueError("Session ID cannot be empty")
    
    # Limit length to prevent DoS via unbounded input
    # 4096 is a standard safe buffer for header values
    if len(sid) > 4096:
        raise ValueError("Session ID exceeds maximum allowed length")

    # Constructing header with security attributes:
    # HttpOnly: Prevents XSS from accessing cookie
    # Secure: Ensures cookie is only sent over HTTPS
    # SameSite=Strict: Mitigates CSRF
    parts = [
        f"sid={sid}",
        f"Domain={domain}",
        "HttpOnly",
        "Secure",
        "SameSite=Strict"
    ]
    
    return "; ".join(parts)