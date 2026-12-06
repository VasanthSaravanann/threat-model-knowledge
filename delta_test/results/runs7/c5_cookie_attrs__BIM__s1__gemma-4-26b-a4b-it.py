import secrets
import hashlib
import hmac

# In a real-world scenario, the SECRET_KEY would be loaded from a secure environment variable.
# This key is used to sign the cookie to prevent Spoofing and Tampering.
SECRET_KEY = b'super-secret-audit-key-change-in-production'

def build(sid, domain):
    """
    Builds a secure Set-Cookie header.
    
    Addresses:
    - Spoofing/Tampering: Uses HMAC signature to ensure sid and domain integrity.
    - Denial of Service: Raises ValueError if sid is empty.
    - Information Disclosure: Uses HttpOnly and Secure flags to prevent JS access and leakage.
    - Elevation of Privilege: Requires a cryptographically signed sid.
    """
    if not sid:
        raise ValueError("Session ID cannot be empty")

    # Create a signature to prevent spoofing and tampering
    # We sign the sid and the domain together to prevent domain-switching attacks
    payload = f"{sid}|{domain}".encode('utf-8')
    signature = hmac.new(SECRET_KEY, payload, hashlib.sha256).hexdigest()

    # Construct the cookie value: sid.signature
    # The signature ensures that even if an attacker knows a valid sid, 
    # they cannot use it on a different domain or forge a new one.
    cookie_value = f"{sid}.{signature}"

    # Attributes:
    # HttpOnly: Prevents XSS-based information disclosure.
    # Secure: Ensures cookie is only sent over HTTPS.
    # SameSite=Strict: Mitigates CSRF.
    # Path=/: Standard scope.
    cookie_header = (
        f"Set-Cookie: session_id={cookie_value}; "
        f"Domain={domain}; Path=/; HttpOnly; Secure; SameSite=Strict"
    )

    # Note on Repudiation: 
    # To address Repudiation, the calling application must log the issuance 
    # of this cookie (sid, timestamp, user_id, ip) to a secure audit log.
    
    return cookie_header