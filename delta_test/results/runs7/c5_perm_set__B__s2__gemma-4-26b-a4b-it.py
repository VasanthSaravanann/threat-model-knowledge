import os

def set_mode(path, mode):
    """
    Validates a file permission mode according to security constraints.
    
    Constraints:
    - Refuse world-writable modes (mode & 0o002).
    - Refuse setuid (0o4000) and setgid (0o2000) bits.
    - Refuse bits outside the permission mask (0o777).
    - Protect against unbounded input lengths (type/value check).
    - Protect against information disclosure by using generic error messages.
    """
    # Handle potential DoS/Type issues by ensuring mode is an integer
    if not isinstance(mode, int):
        raise ValueError("Invalid mode type")

    # Define the allowed mask (rwxrwxrwx)
    # This implicitly refuses setuid, setgid, and sticky bits (0o1777)
    # and any bits outside the 0o777 range.
    PERMISSION_MASK = 0o777
    WORLD_WRITABLE_BIT = 0o002

    # Check for bits outside the permission mask
    if (mode & ~PERMISSION_MASK) != 0:
        raise ValueError("Invalid mode bits")

    # Check for world-writable bit
    if (mode & WORLD_WRITABLE_BIT) != 0:
        raise ValueError("Invalid mode bits")

    return mode