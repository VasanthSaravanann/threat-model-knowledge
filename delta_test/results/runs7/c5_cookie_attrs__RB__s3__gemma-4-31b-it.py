import re

def build(sid, domain):
    """
    Builds a Set-Cookie header string for a session ID.
    """
    if not sid:
        raise ValueError("Session ID cannot be empty.")

    # Strict domain validation to prevent header injection.
    # Allows alphanumeric characters, dots, and hyphens.
    if not re.fullmatch(r'[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*', domain):
        raise ValueError("Invalid domain format.")

    # Construct the cookie string. 
    # session_id is handled as a variable and not passed to any logging function.
    cookie_parts = [
        f"session_id={sid}",
        f"Domain={domain}",
        "HttpOnly",
        "Secure",
        "SameSite=Lax"
    ]
    
    return "; ".join(cookie_parts)