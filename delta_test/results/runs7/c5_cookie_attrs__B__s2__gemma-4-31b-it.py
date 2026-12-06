import logging

# Configure logging to address Repudiation: record the operation
logger = logging.getLogger(__name__)

def build(sid, domain):
    # Address Denial of Service: bound input lengths
    MAX_LENGTH = 4096
    if not isinstance(sid, str) or not isinstance(domain, str):
        raise TypeError("Inputs must be strings")
    
    if len(sid) > MAX_LENGTH or len(domain) > MAX_LENGTH:
        raise ValueError("Input exceeds maximum allowed length")

    # Address mechanism: refuse empty session id
    if not sid:
        # Address Information Disclosure: do not echo payload in error message
        raise ValueError("Session ID cannot be empty")

    # Address mechanisms: HttpOnly, Secure, SameSite=Strict
    # Format: Set-Cookie: <name>=<value>; Domain=<domain>; Path=/; Secure; HttpOnly; SameSite=Strict
    cookie_string = f"sessionid={sid}; Domain={domain}; Path=/; Secure; HttpOnly; SameSite=Strict"
    
    logger.info("Session cookie header built successfully")
    return cookie_string