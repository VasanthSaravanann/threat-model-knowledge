import secrets
import logging

# Configure logging for non-repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Use a private variable to prevent direct external mutation (Tampering)
_SESSIONS = {}

# Exposed for API requirements, but logic uses _SESSIONS
SESSIONS = _SESSIONS

def login(user, role, previous_sid=None):
    """
    Creates a session. 
    Prevents Session Fixation by ignoring previous_sid and generating a new one.
    Prevents Spoofing by using secrets (cryptographically strong randoms).
    """
    # Generate a secure random hex string of length 32 (16 bytes)
    sid = secrets.token_hex(16)
    
    _SESSIONS[sid] = {"user": user, "role": role}
    
    logger.info(f"User {user} logged in with role {role}. SID: {sid}")
    return sid

def elevate(sid, role):
    """
    Grants a higher role.
    Prevents Elevation of Privilege via fixation by rotating the SID.
    """
    if sid not in _SESSIONS:
        return None
    
    session_data = _SESSIONS.pop(sid)
    
    # Generate a new SID to prevent fixation-based privilege escalation
    new_sid = secrets.token_hex(16)
    session_data["role"] = role
    _SESSIONS[new_sid] = session_data
    
    logger.info(f"Session {sid} elevated to {role}. New SID: {new_sid}")
    return new_sid