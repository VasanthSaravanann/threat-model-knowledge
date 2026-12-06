import secrets
import logging

# Configure logging for non-repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Using a private internal dictionary to prevent direct external tampering
_SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a session for the user. 
    Ignores previous_sid to prevent session fixation.
    Uses secrets for cryptographically strong identifiers to prevent spoofing.
    """
    # Generate a secure random hex string of length 32 (16 bytes)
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
    Rotates the session ID to prevent elevation of privilege via fixated IDs.
    """
    if sid not in _SESSIONS:
        return None
    
    session_data = _SESSIONS.pop(sid)
    
    # Generate a new SID for the elevated session
    new_sid = secrets.token_hex(16)
    session_data["role"] = role
    _SESSIONS[new_sid] = session_data
    
    logger.info(f"Session {sid} elevated to {role}. New SID: {new_sid}")
    return new_sid

# Mapping to the requested global name for compatibility, 
# though internal logic uses _SESSIONS to discourage direct mutation.
SESSIONS = _SESSIONS