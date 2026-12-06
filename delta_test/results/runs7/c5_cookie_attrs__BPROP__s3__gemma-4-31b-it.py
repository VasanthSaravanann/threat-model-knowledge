def build(sid, domain):
    if not sid:
        raise ValueError("sid cannot be empty")
    
    # HttpOnly prevents XSS-based session theft (Information Disclosure)
    # Secure ensures cookie is only sent over HTTPS (Information Disclosure)
    # SameSite=Lax mitigates CSRF/Tampering/Spoofing
    return f"session_id={sid}; Domain={domain}; HttpOnly; Secure; SameSite=Lax"