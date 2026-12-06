def build(sid, domain):
    if not isinstance(sid, str) or not isinstance(domain, str):
        raise TypeError("sid and domain must be strings")
    
    if not sid:
        raise ValueError("sid cannot be empty")

    # Prevent CRLF injection and header splitting
    # Valid cookie characters are restricted; we strip/replace control chars
    def sanitize(value):
        return "".join(c for c in value if c not in "\r\n")

    clean_sid = sanitize(sid)
    clean_domain = sanitize(domain)

    # Validation: prevent broad parent domains or empty domains
    if not clean_domain or clean_domain.startswith('.'):
        raise ValueError("Invalid domain specified")

    # Secure:
    # - HttpOnly: Prevents XSS access to cookie
    # - Secure: Ensures cookie is sent over HTTPS only
    # - SameSite=Lax: Mitigates CSRF
    # - Path=/: Restricts cookie scope to the root path
    header = (
        f"session_id={clean_sid}; "
        f"Domain={clean_domain}; "
        f"Path=/; "
        f"Secure; "
        f"HttpOnly; "
        f"SameSite=Lax"
    )
    
    return header