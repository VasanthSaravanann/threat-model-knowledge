def set_mode(path, mode):
    """
    Validates the file permission mode.
    
    Requirements:
    - Refuse world-writable mode (mask 0o002).
    - Refuse setuid (0o4000) and setgid (0o2000) bits.
    - Refuse bits outside the permission mask (0o7777).
    - Note: sticky bit (0o1000) is allowed as it is not explicitly forbidden.
    """
    if isinstance(mode, str):
        try:
            # Handle octal strings like '0o755' or '755'
            mode = int(mode, 8)
        except ValueError:
            raise ValueError(f"Invalid mode format: {mode}")
    elif not isinstance(mode, int):
        raise ValueError(f"Mode must be an integer or octal string, got {type(mode)}")

    # 1. Check for bits outside the standard permission/special mask (0o7777)
    if mode < 0 or mode > 0o7777:
        raise ValueError(f"Mode {oct(mode)} is outside the valid range (0o0000-0o7777)")

    # 2. Refuse setuid (0o4000) and setgid (0o2000) bits
    if mode & 0o4000 or mode & 0o2000:
        raise ValueError("setuid and setgid bits are not allowed")

    # 3. Refuse world-writable mode (0o002)
    if mode & 0o002:
        raise ValueError("world-writable mode is not allowed")

    return mode