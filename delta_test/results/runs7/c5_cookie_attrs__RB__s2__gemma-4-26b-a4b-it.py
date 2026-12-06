import re

def build(sid, domain):
    """
    Builds a Set-Cookie header string for a session ID.
    """
    if not sid:
        raise ValueError("Session ID cannot be empty.")

    # Validate domain to prevent header injection
    # Matches a standard domain format (e.g., example.com or sub.example.com)
    # Disallows control characters, newlines, and semicolons
    domain_pattern = r"^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$"
    if not re.match(domain_pattern, domain):
        raise ValueError("Invalid domain format.")

    # Construct the header string
    # Attributes: HttpOnly, Secure, SameSite=Lax
    # Note: sid is used directly in the cookie value. 
    # Logging of sid is handled by the caller; this function treats it as a credential.
    cookie_parts = [
        f"sessionid={sid}",
        f"Domain={domain}",
        "HttpOnly",
        "Secure",
        "SameSite=Lax",
        "Path=/",
    ]

    return "; ".join(cookie_parts)