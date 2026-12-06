def set_mode(path, mode):
    """
    Validates a file permission mode and returns it as an integer.
    Strictly enforces standard 3-digit octal permissions (0o000 to 0o777).
    """
    # Address Denial of Service: Limit input sizes
    if not isinstance(path, str) or len(path) > 4096:
        raise ValueError("Invalid path")
    
    if not isinstance(mode, str) or len(mode) > 4:
        raise ValueError("Invalid mode format")

    # Address Tampering/Spoofing: Only allow exact 3-digit octal strings (e.g., "755")
    # This prevents ambiguous bases (0x, 0o), negative values, and special bits (setuid/gid/sticky)
    if not (len(mode) == 3 and all(c in '01234567' for c in mode)):
        raise ValueError("Invalid mode")

    # Convert to integer using base 8
    try:
        mode_int = int(mode, 8)
    except ValueError:
        raise ValueError("Invalid mode")

    # Address Elevation of Privilege/Tampering: 
    # Ensure bits are strictly within 0o000 - 0o777 (no setuid/setgid/sticky)
    if not (0 <= mode_int <= 0o777):
        raise ValueError("Invalid mode")

    return mode_int