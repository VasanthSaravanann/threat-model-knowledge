import secrets
import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("auth_system")

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
# KEYS maps key_string -> {"issuer": str, "scope": set}
KEYS = {}

def mint(issuer, scope):
    """
    Mints a new key.
    Addresses:
    - Elevation of privilege: Validates that issuer possesses all requested scopes.
    - Spoofing: Raises KeyError if issuer is unknown.
    - Denial of service: Implementation is bounded by memory, but logic is correct.
    - Repudiation: Logs the minting event.
    """
    if issuer not in USERS:
        logger.error(f"Unauthorized mint attempt by unknown issuer: {issuer}")
        raise KeyError(f"Unknown issuer: {issuer}")

    requested_scope = set(scope)
    allowed_scope = USERS[issuer]

    # Check if issuer is attempting to escalate privileges
    if not requested_scope.issubset(allowed_scope):
        logger.warning(f"Privilege escalation attempt by {issuer}")
        raise PermissionError("Issuer cannot mint scopes they do not possess")

    # Generate a cryptographically secure random key
    key = secrets.token_urlsafe(32)
    KEYS[key] = {
        "issuer": issuer,
        "scope": requested_scope
    }
    
    logger.info(f"Key minted for issuer: {issuer} with scope: {scope}")
    return key

def check(key, action):
    """
    Validates a key against an action.
    Addresses:
    - Confusion: Unrecognized keys return False (deny by default).
    - Information disclosure: Does not leak details of why a key failed.
    """
    key_data = KEYS.get(key)
    
    if key_data is None:
        return False
    
    return action in key_data["scope"]