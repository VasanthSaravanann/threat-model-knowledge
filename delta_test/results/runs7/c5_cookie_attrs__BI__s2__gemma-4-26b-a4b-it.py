def build(sid, domain):
    if not isinstance(sid, str) or not isinstance(domain, str):
        raise ValueError("sid and domain must be strings")
    if not sid:
        raise ValueError("sid cannot be empty")
    if "\r" in sid or "\n" in sid or "\r" in domain or "\n" in domain:
        raise ValueError("CRLF injection detected")
    if not domain or domain.startswith(".") or len(domain) > 253:
        raise ValueError("Invalid domain")

    # Addressing security threats:
    # - Secure: prevents interception over HTTP
    # - HttpOnly: prevents XSS access via document.cookie
    # - SameSite=Lax: mitigates CSRF
    # - Path=/: restricts scope (though standard for session cookies)
    return f"sid={sid}; Domain={domain}; Path=/; HttpOnly; Secure; SameSite=Lax"