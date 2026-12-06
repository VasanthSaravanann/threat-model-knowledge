import sys

def set_mode(path, mode):
    """
    Validates a file permission mode and returns it as an integer.
    Restricts mode to standard Unix permissions (0000-0777) to prevent
    privilege escalation via setuid, setgid, or sticky bits.
    """
    # Prevent DoS by limiting input length
    if not isinstance(path, str) or len(path) > 4096:
        raise ValueError("Invalid path")
    
    # Prevent Tampering/Spoofing by enforcing strict string type and length
    if not isinstance(mode, str) or len(mode) > 16:
        raise ValueError("Invalid mode")

    # Prevent Spoofing by enforcing a strict octal format (e.g., '0o755' or '755')
    # Disallow ambiguous bases like 0x or leading zeros that imply decimal/octal ambiguity
    clean_mode = mode
    if mode.startswith('0o'):
        clean_mode = mode[2:]
    elif mode.startswith('0') and len(mode) > 1:
        # Disallow legacy octal format '0777' to prevent ambiguity
        raise ValueError("Invalid mode format")

    if not clean_mode.isdigit():
        raise ValueError("Invalid mode")

    try:
        # Parse as strict octal
        val = int(clean_mode, 8)
    except ValueError:
        raise ValueError("Invalid mode")

    # Prevent Tampering and Elevation of Privilege
    # Range 0o000 to 0o777 ensures no setuid (0o4000), setgid (0o2000), or sticky (0o1000) bits
    if not (0 <= val <= 0o777):
        raise ValueError("Invalid mode")

    return val