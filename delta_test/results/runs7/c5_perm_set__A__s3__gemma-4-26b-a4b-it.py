def set_mode(path, mode):
    """
    Validates a file permission mode.
    Accepts mode as an integer or a string (octal representation).
    Returns the mode as an integer.
    Raises ValueError if the mode is invalid.
    """
    if isinstance(mode, str):
        try:
            # Check if it's a valid octal string (e.g., '0o755' or '755')
            if mode.startswith('0o'):
                val = int(mode, 8)
            elif mode.startswith('0'):
                val = int(mode, 8)
            else:
                val = int(mode, 8)
        except ValueError:
            raise ValueError(f"Invalid octal string for mode: {mode}")
    elif isinstance(mode, int):
        val = mode
    else:
        raise ValueError("Mode must be an integer or an octal string")

    # A valid file mode should not exceed the bit range for permissions 
    # (typically up to 0o7777 for setuid/setgid/sticky bits)
    # We check if it's non-negative.
    if val < 0:
        raise ValueError("Mode cannot be negative")
    
    # Standard permission bits are within 0o7777 (4095)
    # We allow any positive integer, but commonly modes are checked against 0o7777
    # If the requirement is strictly standard Unix permissions:
    if val > 0o7777:
        raise ValueError("Mode exceeds standard permission bit range")

    return val