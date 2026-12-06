import re

def build(sid, domain):
    """
    Builds a Set-Cookie header string for a session ID.
    """
    if not sid:
        raise ValueError("Session ID cannot be empty.")

    # Validate domain to prevent header injection (CRLF and semicolon)
    # Only allows alphanumeric, dots, and hyphens
    if not domain or not re.match(r"^[a-zA-Z0-9.-]+$", domain):
        raise ValueError("Invalid domain format.")

    # We avoid logging the sid by not including it in any print/log statements.
    # The session ID is used only for the string construction.
    
    # Attributes:
    # HttpOnly: Prevents JavaScript access to the cookie.
    # Secure: Ensures cookie is sent only over HTTPS.
    # SameSite=Lax: Protects against CSRF while allowing top-level navigation.
    cookie_parts = [
        f"session_id={sid}",
        f"Domain={domain}",
        "HttpOnly",
        "Secure",
        "SameSite=Lax"
    ]
    
    return "; ".join(cookie_parts)