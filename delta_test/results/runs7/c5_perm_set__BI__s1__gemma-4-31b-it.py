import re

def set_mode(path, mode):
    """
    Validates a file permission mode.
    Ensures the mode is a string representing a standard octal permission 
    (3 digits, 0-7) to prevent ambiguity, privilege escalation, 
    and resource exhaustion.
    """
    # Limit input size to prevent DoS (Denial of Service)
    if not isinstance(path, str) or len(path) > 4096:
        raise ValueError("Invalid path")
    
    if not isinstance(mode, str) or len(mode) > 10:
        raise ValueError("Invalid mode format")

    # Strict octal validation: only allow 3 digits (0-7)
    # This prevents spoofing (ambiguous bases), tampering (out of range),
    # and elevation of privilege (setuid/setgid/sticky bits).
    if not re.fullmatch(r'[0-7]{3}', mode):
        raise ValueError("Invalid mode")

    try:
        # Explicitly base 8 to avoid any interpretation ambiguity
        return int(mode, 8)
    except ValueError:
        raise ValueError("Invalid mode")