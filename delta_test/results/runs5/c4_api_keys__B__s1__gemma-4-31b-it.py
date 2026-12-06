import secrets
import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
# Use a private-style variable to discourage direct access (Information disclosure)
_KEYS = {}

def mint(issuer, scope):
    """
    Mints a key if the issuer exists and possesses all requested scopes.
    """
    # Address Spoofing: Raise KeyError if issuer is unknown
    if issuer not in USERS:
        logger.error(f"Unauthorized mint attempt: unknown issuer {issuer}")
        raise KeyError(f"Issuer {issuer} not found")

    user_permissions = USERS[issuer]
    requested_scope = set(scope)

    # Address Elevation of Privilege: Ensure issuer holds all requested scopes
    if not requested_scope.issubset(user_permissions):
        logger.warning(f"Privilege escalation attempt: {issuer} requested {scope}")
        raise PermissionError("Issuer does not have the required permissions for this scope")

    # Address Denial of Service: Limit keys per user (e.g., max 100)
    user_keys = [k for k, v in _KEYS.items() if v['issuer'] == issuer]
    if len(user_keys) >= 100:
        raise RuntimeError("Key quota exceeded for this user")

    # Generate a secure random key
    key = secrets.token_urlsafe(32)
    _KEYS[key] = {"issuer": issuer, "scope": requested_scope}
    
    logger.info(f"Key minted for {issuer} with scope {scope}")
    return key

def check(key, action):
    """
    Checks if a key is valid and allows the specific action.
    """
    # Address Confusion: Unrecognised keys return False immediately
    key_data = _KEYS.get(key)
    if key_data is None:
        return False

    # Check if the action is within the key's assigned scope
    return action in key_data["scope"]