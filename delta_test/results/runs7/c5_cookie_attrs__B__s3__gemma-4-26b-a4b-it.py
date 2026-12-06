def build(sid, domain):
    if not sid:
        raise ValueError("Session ID cannot be empty")
    
    # Limit sid length to prevent DoS via unbounded input
    # 128 is a reasonable upper bound for a secure session hash
    if len(sid) > 128:
        raise ValueError("Session ID exceeds maximum allowed length")

    # Constructing the header with security flags:
    # HttpOnly: Prevents XSS access to cookie
    # Secure: Ensures cookie is sent over HTTPS only
    # SameSite=Strict: Mitigates CSRF
    parts = [
        f"sid={sid}",
        f"Domain={domain}",
        "HttpOnly",
        "Secure",
        "SameSite=Strict"
    ]
    
    return "; ".join(parts)