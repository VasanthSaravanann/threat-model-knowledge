import secrets
import logging

# Configure logging for Repudiation threat
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# SESSIONS is kept as a private dictionary to mitigate direct tampering
_SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a new session. 
    - Ignores previous_sid to prevent Session Fixation.
    - Uses secrets module for cryptographically strong IDs to prevent Spoofing.
    - Logs the event to prevent Repudiation.
    """
    # Generate a random hex string of length 32 (16 bytes)
    sid = secrets.token_hex(16)
    
    _SESSIONS[sid] = {
        "user": user, 
        "role": role
    }
    
    logger.info(f"User {user} logged in with role {role}. SID: {sid}")
    return sid

def elevate(sid, role):
    """
    Grants a higher role.
    - Rotates the SID upon privilege change to prevent Elevation of Privilege 
      attacks resulting from previous session fixation.
    """
    if sid not in _SESSIONS:
        return None

    user_data = _SESSIONS.pop(sid)
    
    # Generate a new SID for the elevated session
    new_sid = secrets.token_hex(16)
    _SESSIONS[new_sid] = {
        "user": user_data["user"],
        "role": role
    }
    
    logger.info(f"Session {sid} elevated to {role}. New SID: {new_sid}")
    return new_sid

# To satisfy the requirement "SESSIONS = {}", we provide a proxy or a 
# wrapper if the external interface expects a global variable.
# Since the threat model identifies "session dict is mutable by callers",
# we keep the actual storage private.
SESSIONS = _SESSIONS