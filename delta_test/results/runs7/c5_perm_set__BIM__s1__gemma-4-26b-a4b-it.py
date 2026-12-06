import logging

logger = logging.getLogger(__name__)

def set_mode(path, mode):
    """
    Validates a file permission mode.
    
    Addresses:
    - Spoofing: Ensures path is a string.
    - Tampering: Validates mode is an integer.
    - Repudiation: Logs invalid attempts.
    - Information Disclosure: Generic error messages.
    - Denial of Service: Limits input size/type.
    - Elevation of Privilege: Rejects SUID/SGID/Sticky bits.
    """
    if not isinstance(path, str):
        logger.warning("Invalid path type provided.")
        raise ValueError("Invalid input.")

    # Prevent DoS by checking type and size before processing
    if not isinstance(mode, int):
        logger.warning(f"Tampering attempt: mode is {type(mode)} instead of int.")
        raise ValueError("Invalid input.")

    # Check for SUID (04000), SGID (02000), or Sticky bit (01000)
    # These are bits 11, 12, 13 in a 16-bit integer (octal 04000, 02000, 01000)
    # We mask the mode with 07000 to see if any of these bits are set.
    if mode & 0o7000:
        logger.warning(f"Privilege Escalation attempt: mode {oct(mode)} contains special bits.")
        raise ValueError("Invalid input.")

    # Validate that the mode is within the standard 0o777 range (permissions only)
    if not (0 <= mode <= 0o777):
        logger.warning(f"Invalid mode range: {oct(mode)}.")
        raise ValueError("Invalid input.")

    return mode