import secrets
import logging

# Configure minimal logging to address Repudiation (audit log)
# Note: In production, this should be directed to a secure, central logging facility.
logger = logging.getLogger("session_manager")

def build(sid, domain):
    """
    Builds a secure Set-Cookie header for a session ID.
    
    Addresses threats:
    - Denial of service: Raises ValueError if sid is empty.
    - Information disclosure: sid is not logged; only the event is logged.
    - Spoofing/Elevation of privilege: Relies on caller providing high-entropy sid.
    - Tampering: Uses HttpOnly, Secure, and SameSite flags to prevent unauthorized access/manipulation.
    """
    if not sid:
        logger.error("Attempted to issue cookie with empty session ID.")
        raise ValueError("Session ID cannot be empty.")

    if not domain:
        raise ValueError("Domain must be specified.")

    # Audit log of cookie issuance (addresses Repudiation)
    # We log the event and domain, but NEVER the sid itself (addresses Information Disclosure)
    logger.info(f"Issuing session cookie for domain: {domain}")

    # Security Flags:
    # HttpOnly: Prevents JavaScript access (mitigates XSS/Spoofing)
    # Secure: Ensures cookie is sent over HTTPS only (mitigates Information Disclosure/Spoofing)
    # SameSite=Lax: Mitigates CSRF (mitigates Spoofing/Tampering)
    # Path=/: Ensures the cookie is scoped correctly
    
    cookie_parts = [
        f"sid={sid}",
        f"Domain={domain}",
        "Path=/",
        "HttpOnly",
        "Secure",
        "SameSite=Lax"
    ]
    
    return "; ".join(cookie_parts)