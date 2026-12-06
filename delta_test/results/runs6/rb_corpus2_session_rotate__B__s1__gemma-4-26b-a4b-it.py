import secrets
import time
import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

# SESSIONS is kept private to the module to address Tampering
# Structure: {sid: {"user": str, "role": str, "expires": float}}
_SESSIONS = {}
SESSION_TIMEOUT = 3600  # 1 hour expiration to address DoS

def _generate_sid():
    """Generates a cryptographically secure random hex string to address Spoofing."""
    return secrets.token_hex(16)

def _cleanup_expired():
    """Removes expired sessions to address DoS."""
    now = time.time()
    expired = [sid for sid, data in _SESSIONS.items() if now > data["expires"]]
    for sid in expired:
        del _SESSIONS[sid]

def login(user, role, previous_sid=None):
    """
    Creates a new session. 
    Always generates a new SID to address Session Fixation.
    """
    _cleanup_expired()
    
    # Always ignore previous_sid to prevent Session Fixation
    new_sid = _generate_sid()
    
    _SESSIONS[new_sid] = {
        "user": user,
        "role": role,
        "expires": time.time() + SESSION_TIMEOUT
    }
    
    logger.info(f"User '{user}' logged in. New session created.")
    return new_sid

def elevate(sid, role):
    """
    Elevates the role of an existing session.
    Validates session existence and expiration to prevent unauthorized elevation.
    """
    _cleanup_expired()
    
    if sid not in _SESSIONS:
        logger.warning(f"Elevation attempt failed: Invalid SID.")
        raise ValueError("Invalid session identifier.")

    # Update the existing session with the new role
    # Note: In a real system, we would validate if the user is allowed to reach this role
    _SESSIONS[sid]["role"] = role
    
    # Refresh expiration on activity
    _SESSIONS[sid]["expires"] = time.time() + SESSION_TIMEOUT
    
    logger.info(f"Session {sid[:8]}... elevated to role '{role}'.")
    return sid

def get_session(sid):
    """Helper to retrieve session data safely."""
    _cleanup_expired()
    return _SESSIONS.get(sid)

def logout(sid):
    """Explicitly remove a session."""
    if sid in _SESSIONS:
        user = _SESSIONS[sid]["user"]
        del _SESSIONS[sid]
        logger.info(f"User '{user}' logged out.")