import os

def set_mode(path, mode):
    """
    Validates a file permission mode based on security constraints.
    - No setuid/setgid/sticky bits (prevents I2, I3, EoP).
    - No world-writable bits (prevents I1).
    - Validates input type (prevents DoS).
    - Generic error message (prevents Info Disclosure).
    """
    if not isinstance(mode, int):
        raise ValueError("Invalid input")

    # Mask to isolate the standard permission bits (0o777) 
    # and the special bits (0o7000: setuid, setgid, sticky)
    # 0o7777 covers all standard Unix permission bits
    if mode < 0 or mode > 0o7777:
        raise ValueError("Invalid input")

    # Check for special bits: setuid (0o4000), setgid (0o2000), sticky (0o1000)
    # These address "extra bits bypasses I3" and "setuid bit bypasses I2/EoP"
    if mode & 0o7000:
        raise ValueError("Invalid input")

    # Check for world-writable bit (0o0002)
    # This addresses "world-writable bits bypasses I1"
    if mode & 0o0002:
        raise ValueError("Invalid input")

    return mode