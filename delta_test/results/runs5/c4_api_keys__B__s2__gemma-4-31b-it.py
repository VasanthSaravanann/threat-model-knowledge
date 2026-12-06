import secrets
import logging

# Configure logging for repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}
MAX_KEYS_PER_USER = 100
USER_KEY_COUNT = {user: 0 for user in USERS}

def mint(issuer, scope):
    global KEYS
    # Address Spoofing: Verify issuer exists
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    # Address Elevation of Privilege: Ensure requested scope is a subset of user permissions
    requested_scope = set(scope)
    if not requested_scope.issubset(USERS[issuer]):
        raise PermissionError("Issuer does not have the required permissions for this scope")
    
    # Address Denial of Service: Bound keys per user
    if USER_KEY_COUNT[issuer] >= MAX_KEYS_PER_USER:
        raise RuntimeError("Maximum key quota reached for this user")
    
    # Generate secure random key
    key = secrets.token_urlsafe(32)
    KEYS[key] = requested_scope
    USER_KEY_COUNT[issuer] += 1
    
    # Address Repudiation: Log the minting event
    logger.info(f"Key minted for {issuer} with scope {scope}")
    
    return key

def check(key, action):
    # Address Confusion: If key is not recognized, it must fail (default deny)
    # Also handles Information Disclosure by not revealing existence of keys via errors
    scopes = KEYS.get(key)
    if scopes is None:
        return False
    
    return action in scopes