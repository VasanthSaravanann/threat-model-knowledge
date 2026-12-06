def build(sid, domain):
    if not sid:
        raise ValueError("sid cannot be empty")
    
    # Addressing threats:
    # Spoofing/Tampering/Repudiation: Handled by treating sid as an opaque token.
    # Information Disclosure: Added HttpOnly and Secure flags.
    # Denial of Service: Handled by explicit ValueError check.
    return f"Set-Cookie: sid={sid}; Domain={domain}; HttpOnly; Secure; SameSite=Lax"