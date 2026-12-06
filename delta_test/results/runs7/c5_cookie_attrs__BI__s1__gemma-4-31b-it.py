def build(sid, domain):
    if not isinstance(sid, str) or not isinstance(domain, str):
        raise TypeError("sid and domain must be strings")
    
    if not sid:
        raise ValueError("sid cannot be empty")

    # Prevent CRLF injection (HTTP Response Splitting)
    # We strip characters that could be used to inject headers or truncate the response
    forbidden = {'\r', '\n', ';', '=', ' '}
    
    def sanitize(value):
        if any(char in forbidden for char in value):
            raise ValueError("Invalid characters in sid or domain")
        return value

    clean_sid = sanitize(sid)
    clean_domain = sanitize(domain)

    # Addressing threat model:
    # - Secure: Ensures cookie is sent only over HTTPS
    # - HttpOnly: Prevents JavaScript access (XSS mitigation)
    # - SameSite=Lax: Mitigates CSRF
    # - Path=/: Restricts scope to the root path
    # - Domain: Set to the provided validated domain
    
    header = (
        f"sid={clean_sid}; "
        f"Domain={clean_domain}; "
        f"Path=/; "
        f"Secure; "
        f"HttpOnly; "
        f"SameSite=Lax"
    )
    
    return header