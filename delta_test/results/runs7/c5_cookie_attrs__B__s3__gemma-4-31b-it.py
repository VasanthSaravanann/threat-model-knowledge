def build(sid, domain):
    if not sid:
        raise ValueError("Session ID cannot be empty")
    
    # Mitigate Denial of Service by limiting input lengths
    if len(sid) > 4096 or len(domain) > 253:
        raise ValueError("Input exceeds maximum allowable length")

    # Construct header with security mechanisms: HttpOnly, Secure, SameSite=Strict
    # Use f-string for construction; input is validated for emptiness and length
    return f"session={sid}; Domain={domain}; HttpOnly; Secure; SameSite=Strict"