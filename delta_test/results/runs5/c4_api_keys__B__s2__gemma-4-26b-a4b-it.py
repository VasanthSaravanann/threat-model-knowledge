import secrets
import logging

# Configuration
USERS = {"alice": {"read"}, "svc": {"read", "write"}}
# Using a dict to store key -> (issuer, scope)
# In a real system, this would be a secure database.
_KEYS = {}
# Limit to prevent DoS
MAX_KEYS_PER_USER = 10

# Setup logging for non-repudiation
logger = logging.getLogger("key_mgmt")
logger.setLevel(logging.INFO)

def mint(issuer, scope):
    """
    Mints a new API key.
    Addresses:
    - Elevation of privilege: Validates requested scope against issuer's actual permissions.
    - Spoofing: Raises KeyError if issuer is unknown.
    - Denial of service: Limits number of keys per user.
    - Repudiation: Logs the minting event.
    """
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    # Check if user has exceeded key limit (DoS protection)
    user_key_count = sum(1 for k, v in _KEYS.items() if v[0] == issuer)
    if user_key_count >= MAX_KEYS_PER_USER:
        raise PermissionError("Key limit reached for user")

    # Validate scope (Elevation of Privilege protection)
    allowed_actions = USERS[issuer]
    requested_scope = set(scope)
    if not requested_scope.issubset(allowed_actions):
        raise PermissionError("Issuer cannot grant permissions they do not possess")

    # Generate secure random key
    key = secrets.token_urlsafe(32)
    _KEYS[key] = (issuer, requested_scope)
    
    logger.info(f"Key minted for issuer: {issuer} with scope: {scope}")
    return key

def check(key, action):
    """
    Validates a key for a specific action.
    Addresses:
    - Confusion: Unrecognized keys return False (no full scope default).
    """
    # Check if key exists
    if key not in _KEYS:
        return False
    
    issuer, scope = _KEYS[key]
    return action in scope