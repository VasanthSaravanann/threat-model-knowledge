import re

def build(sid, domain):
    if not sid:
        raise ValueError("sid cannot be empty")
    
    # Validate domain to prevent header injection (allow alphanumeric, dots, hyphens)
    if not re.match(r"^[a-zA-Z0-9.-]+$", domain):
        raise ValueError("Invalid domain format")

    # Construct the Set-Cookie header string
    # Requirements: HttpOnly, Secure, SameSite=Lax
    cookie_parts = [
        f"sessionid={sid}",
        "HttpOnly",
        "Secure",
        "SameSite=Lax",
        f"Domain={domain}",
        "Path=/"
    ]
    
    return "; ".join(cookie_parts)