def build(sid, domain):
    if not isinstance(sid, str) or not isinstance(domain, str):
        raise ValueError("sid and domain must be strings")
    
    if not sid:
        raise ValueError("sid cannot be empty")

    if any(c in sid for c in "\r\n") or any(c in domain for c in "\r\n"):
        raise ValueError("CRLF injection detected")

    if not domain or domain.startswith("."):
        raise ValueError("Invalid domain")

    # Set-Cookie attributes addressing security threats:
    # HttpOnly: Prevents XSS access
    # Secure: Ensures transmission over HTTPS only
    # SameSite=Lax: Mitigates CSRF
    # Path=/: Restricts scope (though / is standard, we ensure it is explicit)
    
    return f"sid={sid}; Domain={domain}; Path=/; HttpOnly; Secure; SameSite=Lax"