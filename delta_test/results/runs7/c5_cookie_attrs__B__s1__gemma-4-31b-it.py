def build(sid, domain):
    if not sid:
        raise ValueError("Session ID cannot be empty")
    
    # Mitigate DoS by enforcing reasonable length limits
    # 4096 bytes is a common header limit; we limit inputs to prevent memory exhaustion
    if len(sid) > 4096 or len(domain) > 253:
        raise ValueError("Input exceeds maximum allowed length")

    # Secure mechanisms: HttpOnly, Secure, SameSite=Strict
    # Information disclosure: Generic error messages (handled by the raise above)
    # Repudiation: Out of scope for a pure string-builder function
    return f"sid={sid}; Domain={domain}; HttpOnly; Secure; SameSite=Strict"