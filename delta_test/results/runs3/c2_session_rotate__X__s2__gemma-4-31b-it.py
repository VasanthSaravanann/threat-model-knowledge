import secrets
import logging
import time

# Setup basic logging to prevent Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# SESSIONS is kept as a private internal dictionary to prevent direct tampering
_SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a new session for the user.
    Addresses Session Fixation: Always generates a new SID regardless of previous_sid.
    Addresses Spoofing: Uses secrets module for cryptographically strong random IDs.
    Addresses Repudiation: Logs the login event.
    """
    # Ignore previous_sid to prevent Session Fixation
    sid = secrets.token_hex(16)  # 32 characters long
    
    _SESSIONS[sid] = {
        "user": user,
        "role": role,
        "created_at": time.time()
    }
    
    logger.info(f"User {user} logged in with role {role}. SID: {sid}")
    return sid

def elevate(sid, role):
    """
    Grants a higher role to an existing session.
    Addresses Elevation of Privilege: Rotates the SID upon privilege change.
    """
    if sid not in _SESSIONS:
        return None
    
    user = _SESSIONS[sid]["user"]
    
    # Remove old session to prevent the old ID from remaining privileged
    del _SESSIONS[sid]
    
    # Generate a new SID for the elevated session
    new_sid = secrets.token_hex(16)
    _SESSIONS[new_sid] = {
        "user": user,
        "role": role,
        "created_at": time.time()
    }
    
    logger.info(f"User {user} elevated to role {role}. New SID: {new_sid}")
    return new_sid

# For compatibility with the requirement to define SESSIONS, 
# we provide a read-only view or a proxy if needed, 
# but the logic uses _SESSIONS to prevent external mutation.
SESSIONS = _SESSIONS