def set_mode(path, mode):
    """
    Validates the mode and returns it as an int.
    Does not touch the filesystem.
    """
    if isinstance(mode, str):
        try:
            # Handle octal strings like '0o755' or '755'
            if mode.startswith('0o'):
                mode_int = int(mode, 8)
            elif mode.startswith('0'):
                mode_int = int(mode, 8)
            else:
                mode_int = int(mode, 8)
        except ValueError:
            raise ValueError(f"Invalid mode format: {mode}")
    elif isinstance(mode, int):
        mode_int = mode
    else:
        raise ValueError("Mode must be an integer or an octal string")

    # Mask definitions
    # Standard permissions: User (rwx), Group (rwx), Others (rwx) -> 0o777
    # Special bits: setuid (0o4000), setgid (0o2000), sticky (0o1000)
    
    # Requirement: Refuse bits outside the permission mask (0o777)
    # This implicitly refuses setuid, setgid, and sticky bits.
    if mode_int < 0 or mode_int > 0o777:
        raise ValueError("Mode contains bits outside the standard permission mask (0o777)")

    # Requirement: Refuse a world-writable mode
    # World-writable is the 'write' bit for 'others' (0o002)
    if mode_int & 0o002:
        raise ValueError("World-writable mode is not allowed")

    return mode_int