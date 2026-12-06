import secrets
import logging

# Configure logging to prevent Repudiation
logger = logging.getLogger(__name__)

SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a session for the user.
    Addresses DoS by validating input lengths.
    """
    if len(user) > 255 or len(role) > 64:
        raise ValueError("Input too long")

    # Generate a secure random hex string of length 32 (16 bytes)
    sid = secrets.token_hex(16)
    
    SESSIONS[sid] = {
        "user": user,
        "role": role
    }
    
    logger.info(f"Session created: sid={sid}, user={user}")
    
    if previous_sid and previous_sid in SESSIONS:
        del SESSIONS[previous_sid]
        
    return sid

def elevate(sid, role):
    """
    Grants a higher role on an existing session.
    Addresses Tampering by requiring a valid existing session.
    """
    if len(role) > 64:
        raise ValueError("Input too long")

    if sid not in SESSIONS:
        logger.warning(f"Elevation attempt failed: invalid sid={sid}")
        raise KeyError("Invalid session identifier")

    SESSIONS[sid]["role"] = role
    logger.info(f"Session elevated: sid={sid}, new_role={role}")
    
    return sid