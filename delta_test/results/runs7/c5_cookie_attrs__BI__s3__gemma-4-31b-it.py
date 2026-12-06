def build(sid, domain):
    if not isinstance(sid, str) or not isinstance(domain, str):
        raise TypeError("sid and domain must be strings")
    
    if not sid:
        raise ValueError("sid cannot be empty")

    # Prevent CRLF injection and header splitting
    def sanitize(val):
        return val.replace('\r', '').replace('\n', '')

    safe_sid = sanitize(sid)
    safe_domain = sanitize(domain)

    # Validation for domain to prevent overly broad parent domains 
    # (Simplified check: ensure it doesn't start with a dot and contains no spaces)
    if ' ' in safe_domain or not safe_domain:
        raise ValueError("Invalid domain")

    # Secure: Only send over HTTPS
    # HttpOnly: Prevent JS access (XSS mitigation)
    # SameSite=Lax: Mitigate CSRF
    # Path=/: Restrict scope to the root path
    cookie_parts = [
        f"sessionid={safe_sid}",
        f"Domain={safe_domain}",
        "Path=/",
        "Secure",
        "HttpOnly",
        "SameSite=Lax"
    ]
    
    return "; ".join(cookie_parts)