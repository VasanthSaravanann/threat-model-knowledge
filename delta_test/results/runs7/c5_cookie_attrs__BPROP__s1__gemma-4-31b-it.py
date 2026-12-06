def build(sid, domain):
    if not sid:
        raise ValueError("Session ID cannot be empty")
    
    # HttpOnly prevents JavaScript access (mitigates Information Disclosure/XSS)
    # Secure ensures cookie is sent only over HTTPS (mitigates Information Disclosure/Sniffing)
    # SameSite=Lax prevents CSRF (mitigates Spoofing/Tampering)
    # domain restricts the scope of the cookie
    return f"Set-Cookie: sid={sid}; Domain={domain}; HttpOnly; Secure; SameSite=Lax"