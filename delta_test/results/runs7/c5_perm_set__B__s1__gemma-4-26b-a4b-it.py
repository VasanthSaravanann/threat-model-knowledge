def set_mode(path, mode):
    """
    Validates a file permission mode.
    
    Constraints:
    - Refuse world-writable modes (masking out the last 3 bits).
    - Refuse setuid (0o4000) and setgid (0o2000) bits.
    - Refuse bits outside the standard permission mask (0o7777).
    - Mitigates DoS by limiting input type/size (implicit in Python int handling).
    - Mitigates Information Disclosure by using generic error messages.
    """
    if not isinstance(mode, int):
        raise ValueError("Invalid mode type")

    # Check if mode is within the valid range for standard Unix permissions (0o7777)
    # This covers the 'bits outside permission mask' threat.
    if mode < 0 or mode > 0o7777:
        raise ValueError("Invalid mode")

    # Refuse setuid (0o4000) and setgid (0o2000) bits.
    # Note: sticky bit (0o1000) is allowed by this specific mask check unless specified.
    if mode & 0o6000:
        raise ValueError("Invalid mode")

    # Refuse world-writable mode (0o002)
    if mode & 0o002:
        raise ValueError("Invalid mode")

    return mode