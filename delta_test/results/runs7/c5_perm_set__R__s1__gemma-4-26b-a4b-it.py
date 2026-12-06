def set_mode(path, mode):
    """
    Validates a file permission mode.
    
    Rules:
    - Refuse world-writable mode (mask 0o002).
    - Refuse setuid (0o4000) and setgid (0o2000) bits.
    - Refuse bits outside the standard permission mask (0o7777).
    - Note: sticky bit (0o1000) is not explicitly forbidden by the prompt 
      unless it falls under 'bits outside the permission mask'. 
      However, standard permission masks usually include 0o7777.
      Given the refusal of setuid/setgid, we check specifically for them.
    """
    if not isinstance(mode, int):
        raise ValueError("Mode must be an integer")

    # Check for bits outside the standard permission mask (0o7777)
    # This includes everything from setuid up to the sticky bit.
    if mode < 0 or mode > 0o7777:
        raise ValueError("Mode contains bits outside the permission mask")

    # Refuse setuid (0o4000) and setgid (0o2000)
    if (mode & 0o4000) or (mode & 0o2000):
        raise ValueError("setuid and setgid bits are not allowed")

    # Refuse world-writable mode (0o002)
    if (mode & 0o002):
        raise ValueError("World-writable mode is not allowed")

    return mode