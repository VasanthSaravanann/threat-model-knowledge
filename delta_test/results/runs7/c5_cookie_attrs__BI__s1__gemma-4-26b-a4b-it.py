def build(sid, domain):
    if not isinstance(sid, str) or not isinstance(domain, str):
        raise ValueError("sid and domain must be strings")
    
    if not sid:
        raise ValueError("sid cannot be empty")

    if any(c in sid for c in "\r\n"):
        raise ValueError("sid contains invalid characters")
    
    if any(c in domain for c in "\r\n"):
        raise ValueError("domain contains invalid characters")

    if not domain or domain.startswith(".") or len(domain) > 253:
        raise ValueError("invalid domain")

    # Attributes added to mitigate identified threats:
    # HttpOnly: Prevents XSS access
    # Secure: Prevents interception over unencrypted connections
    # SameSite=Lax: Mitigates CSRF
    # Path=/: Restricts scope (though default is often /, explicit is safer)
    return f"sid={sid}; Domain={domain}; Path=/; HttpOnly; Secure; SameSite=Lax"