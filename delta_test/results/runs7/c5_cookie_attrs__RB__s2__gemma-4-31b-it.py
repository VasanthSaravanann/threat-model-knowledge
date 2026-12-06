import re

def build(sid, domain):
    if not sid:
        raise ValueError("Session ID cannot be empty")

    # Validate domain to prevent header injection (CRLF or unexpected characters)
    # Allows alphanumeric, dots, and hyphens.
    if not re.match(r"^[a-zA-Z0-9\.-]+$", domain):
        raise ValueError("Invalid domain format")

    # Build the Set-Cookie header string
    # Using HttpOnly, Secure, and SameSite=Lax for security and CSRF protection
    cookie_parts = [
        f"session_id={sid}",
        f"Domain={domain}",
        "HttpOnly",
        "Secure",
        "SameSite=Lax"
    ]
    
    return "; ".join(cookie_parts)