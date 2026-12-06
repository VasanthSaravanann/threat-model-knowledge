def build(sid, domain):
    if not sid:
        raise ValueError("Session ID cannot be empty")
    
    # Limit input length to mitigate DoS (unbounded input lengths)
    # Using 4096 as a reasonable upper bound for a cookie value
    if len(sid) > 4096:
        raise ValueError("Session ID exceeds maximum allowed length")

    # Sanitize sid to prevent header injection/information disclosure
    # by ensuring no control characters or newlines are present
    if any(c in sid for c in '\r\n'):
        raise ValueError("Invalid characters in Session ID")

    # Build the cookie string with security attributes:
    # HttpOnly: Prevents XSS access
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