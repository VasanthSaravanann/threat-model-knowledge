import secrets

def build(sid, domain):
    if not sid:
        raise ValueError("Session ID cannot be empty")
    
    # Address threats:
    # - Spoofing/Elevation: Use HttpOnly to prevent JS access, Secure for TLS
    # - Tampering: SameSite=Lax/Strict prevents CSRF and cross-site leakage
    # - Information Disclosure: Secure and HttpOnly flags mitigate leakage vectors
    
    cookie_parts = [
        f"sid={sid}",
        "HttpOnly",
        "Secure",
        f"Domain={domain}",
        "SameSite=Lax",
        "Path=/"
    ]
    
    return "; ".join(cookie_parts)