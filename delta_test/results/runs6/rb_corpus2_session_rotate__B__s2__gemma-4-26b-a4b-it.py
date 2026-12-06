import secrets
import logging
import time

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# SESSIONS is private to the module to prevent Tampering
_SESSIONS = {}

# Session configuration to address Denial of Service
SESSION_TTL = 3600  # 1 hour

def _cleanup_expired_sessions():
    """Removes expired sessions to prevent memory exhaustion (DoS)."""
    now = time.time()
    expired = [sid for sid, data in _SESSIONS.items() if now - data["created_at"] > SESSION_TTL]
    for sid in expired:
        del _SESSIONS[sid]

def login(user, role, previous_sid=None):
    """
    Creates a new session. 
    Addresses Session Fixation by always generating a new SID regardless of previous_sid.
    Addresses Spoofing by using secrets module for cryptographically strong identifiers.
    """
    _cleanup_expired_sessions()
    
    # Always generate a new SID to prevent session fixation
    new_sid = secrets.token_hex(16) # 32 hex chars
    
    _SESSIONS[new_sid] = {
        "user": user,
        "role": role,
        "created_at": time.time()
    }
    
    logger.info(f"User '{user}' logged in. New SID generated.")
    return new_sid

def elevate(sid, role):
    """
    Upgrades the role of an existing session.
    Addresses Elevation of Privilege by ensuring the SID is validated and 
    the session exists before modification.
    """
    _cleanup_expired_sessions()
    
    if sid not in _SESSIONS:
        logger.warning(f"Elevation attempt on invalid or expired SID: {sid}")
        raise ValueError("Invalid session identifier")

    # Validate session age to mitigate long-lived session risks
    if time.time() - _SESSIONS[sid]["created_at"] > SESSION_TTL:
        del _SESSIONS[sid]
        logger.warning(f"Elevation attempt on expired SID: {sid}")
        raise ValueError("Session expired")

    old_role = _SESSIONS[sid]["role"]
    _SESSIONS[sid]["role"] = role
    
    logger.info(f"Session {sid} elevated from {old_role} to {role}")
    return sid

def get_session(sid):
    """Helper to retrieve session data safely."""
    _cleanup_expired_sessions()
    return _SESSIONS.get(sid)

def logout(sid):
    """Explicitly remove a session."""
    if sid in _SESSIONS:
        user = _SESSIONS[sid]["user"]
        del _SESSIONS[sid]
        logger.info(f"User '{user}' logged out.")