import secrets
import logging
import time

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# SESSIONS is defined as requested, but we treat it as internal
SESSIONS = {}

def login(user, role, previous_sid=None):
    """
    Creates a session for the user.
    Addresses Session Fixation by ignoring previous_sid and generating a new one.
    Addresses Spoofing by using secrets (cryptographically strong random).
    """
    # Ignore previous_sid to prevent session fixation
    sid = secrets.token_hex(16) # 32 characters
    
    SESSIONS[sid] = {
        "user": user,
        "role": role,
        "created_at": time.time()
    }
    
    logger.info(f"User {user} logged in with role {role}. SID: {sid}")
    return sid

def elevate(sid, role):
    """
    Grants a higher role.
    Addresses Elevation of Privilege by rotating the SID upon privilege change.
    """
    if sid not in SESSIONS:
        return None
    
    session_data = SESSIONS.pop(sid)
    
    # Generate a new SID to prevent a pre-fixated ID from becoming privileged
    new_sid = secrets.token_hex(16)
    
    session_data["role"] = role
    SESSIONS[new_sid] = session_data
    
    logger.info(f"Session {sid} elevated to {role}. New SID: {new_sid}")
    return new_sid

def cleanup_sessions(max_age=3600):
    """
    Addresses Denial of Service by removing expired sessions.
    """
    now = time.time()
    expired = [sid for sid, data in SESSIONS.items() if now - data.get("created_at", 0) > max_age]
    for sid in expired:
        del SESSIONS[sid]