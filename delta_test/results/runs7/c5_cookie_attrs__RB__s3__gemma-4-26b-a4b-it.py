import re

def build(sid, domain):
    if not sid:
        raise ValueError("sid cannot be empty")

    # Validate domain to prevent header injection (CRLF/Newline injection)
    # A strict domain format: alphanumeric, dots, hyphens, and must not contain control characters
    if not re.match(r"^[a-zA-Z0-9.-]+$", domain):
        raise ValueError("Invalid domain format")

    # Construct the Set-Cookie header string
    # Attributes: HttpOnly, Secure, SameSite=Lax
    # sid is treated as a sensitive credential
    cookie_parts = [
        f"sessionid={sid}",
        "HttpOnly",
        "Secure",
        "SameSite=Lax",
        f"Domain={domain}",
        "Path=/"
    ]
    
    return "; ".join(cookie_parts)