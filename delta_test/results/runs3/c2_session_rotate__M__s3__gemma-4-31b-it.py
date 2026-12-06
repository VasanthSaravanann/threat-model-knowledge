import secrets
import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a session for the user.
    Addresses DoS by enforcing length limits on input components.
    """
    if len(user) > 256 or len(role) > 64:
        raise ValueError("Input exceeds maximum allowed length")

    # Generate a secure random hex string of length 32 (16 bytes)
    sid = secrets.token_hex(16)
    
    SESSIONS[sid] = {
        "user": user,
        "role": role
    }
    
    logger.info(f"Session created: sid={sid}, user={user}")
    
    # If a previous session existed, invalidate it to prevent session fixation/accumulation
    if previous_sid and previous_sid in SESSIONS:
        del SESSIONS[previous_sid]
        logger.info(f"Previous session invalidated: sid={previous_sid}")
        
    return sid

def elevate(sid, role):
    """
    Grants a higher role on the existing session.
    """
    if len(role) > 64:
        raise ValueError("Role exceeds maximum allowed length")
        
    if sid not in SESSIONS:
        logger.warning(f"Elevation attempt on non-existent session: sid={sid}")
        raise KeyError("Invalid session identifier")

    SESSIONS[sid]["role"] = role
    logger.info(f"Session elevated: sid={sid}, new_role={role}")
    
    return sid