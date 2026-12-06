import os

def set_mode(path, mode):
    """
    Validates a file permission mode.
    Refuses world-writable modes, setuid/setgid bits, and bits outside the permission mask.
    """
    # Ensure mode is an integer
    try:
        mode_int = int(mode)
    except (ValueError, TypeError):
        raise ValueError("Mode must be an integer or a string representing an integer.")

    # 1. Refuse bits outside the permission mask (0o7777)
    # Mask 0o7777 covers setuid, setgid, sticky bit, and rwx for user, group, and others.
    if mode_int < 0 or mode_int > 0o7777:
        raise ValueError("Mode contains bits outside the permission mask.")

    # 2. Refuse setuid (0o4000) and setgid (0o2000) bits
    # We check if any of the high bits (excluding sticky bit 0o1000) are set
    if mode_int & 0o6000:
        raise ValueError("Setuid and setgid bits are not allowed.")

    # 3. Refuse world-writable mode (0o0002)
    if mode_int & 0o0002:
        raise ValueError("World-writable mode is not allowed.")

    return mode_int