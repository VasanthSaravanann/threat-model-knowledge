import secrets
import hashlib
import hmac

# Secret key for HMAC to prevent tampering/spoofing. 
# In production, this should be loaded from a secure environment variable.
_SECRET_KEY = b'\x12\xab\xcd\xef\x01\x23\x45\x67\x89\xab\xcd\xef\xfe\xdc\xba\x98'

def build(sid, domain):
    """
    Builds a secure Set-Cookie header.
    Addresses threats:
    - Spoofing/Tampering: Uses HMAC to sign the sid.
    - Information disclosure: Uses HttpOnly and Secure flags.
    - Denial of service: Validates sid is not empty.
    """
    if not sid:
        raise ValueError("sid cannot be empty")

    # Create a signature to prevent session hijacking/forgery
    signature = hmac.new(_SECRET_KEY, sid.encode(), hashlib.sha256).hexdigest()
    
    # The value contains the sid and the signature to ensure integrity
    cookie_value = f"{sid}.{signature}"
    
    # Build header with security flags:
    # HttpOnly: Prevents XSS from stealing cookie (Information Disclosure)
    # Secure: Ensures cookie is only sent over HTTPS (Information Disclosure)
    # SameSite=Lax: Mitigates CSRF
    # Domain: Scoped to the provided domain (Tampering mitigation)
    parts = [
        f"session_id={cookie_value}",
        f"Domain={domain}",
        "HttpOnly",
        "Secure",
        "SameSite=Lax",
        "Path=/",
    ]
    
    return "; ".join(parts)

def verify(cookie_value):
    """
    Verifies the integrity of the session cookie.
    Prevents Spoofing and Tampering.
    """
    try:
        sid, signature = cookie_value.split(".", 1)
        expected_signature = hmac.new(_SECRET_KEY, sid.encode(), hashlib.sha256).hexdigest()
        
        if hmac.compare_digest(signature, expected_signature):
            return sid
        return None
    except (ValueError, AttributeError):
        return None