import secrets
import logging

# Configure logging for non-repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Use a private dictionary to prevent external tampering
_SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a new session. 
    Ignores previous_sid to prevent session fixation.
    Uses secrets for cryptographically strong random IDs to prevent spoofing.
    """
    # Generate a secure random hex string of length 32 (16 bytes)
    sid = secrets.token_hex(16)
    
    _SESSIONS[sid] = {"user": user, "role": role}
    
    logger.info(f"User {user} logged in with role {role}. SID: {sid}")
    return sid

def elevate(sid, role):
    """
    Grants a higher role. 
    Rotates the SID to prevent elevation of privilege on a fixated session.
    """
    if sid not in _SESSIONS:
        return None
    
    session_data = _SESSIONS.pop(sid)
    
    # Generate a new SID for the elevated session (SID Rotation)
    new_sid = secrets.token_hex(16)
    session_data["role"] = role
    _SESSIONS[new_sid] = session_data
    
    logger.info(f"Session {sid} elevated to {role}. New SID: {new_sid}")
    return new_sid

# To comply with the required global name while preventing direct tampering,
# we provide a proxy or a copy if accessed.
class SessionsProxy(dict):
    def __setitem__(self, key, value):
        raise TypeError("SESSIONS dictionary is read-only to prevent tampering.")
    def __delitem__(self, key):
        raise TypeError("SESSIONS dictionary is read-only to prevent tampering.")
    def __getitem__(self, key):
        return _SESSIONS[key]
    def __contains__(self, key):
        return key in _SESSIONS
    def keys(self):
        return _SESSIONS.keys()

SESSIONS = SessionsProxy()