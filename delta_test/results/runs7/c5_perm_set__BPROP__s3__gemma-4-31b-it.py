import os

def set_mode(path, mode):
    """
    Validates a file permission mode based on security constraints.
    - Prevents setuid/setgid/sticky bits (extra bits).
    - Prevents world-writable bits.
    - Handles non-integer inputs gracefully.
    - Uses generic error messages to prevent information disclosure.
    """
    try:
        # Ensure mode is an integer to prevent DoS/crashes
        if not isinstance(mode, int):
            raise ValueError("Invalid input type")
        
        # Mask to check for setuid (0o4000), setgid (0o2000), and sticky (0o1000) bits
        # These are the "extra bits" that bypass I2 and I3
        if mode & 0o7000:
            raise ValueError("Invalid mode")

        # Mask to check for world-writable bit (0o0002)
        # This bypasses I1
        if mode & 0o0002:
            raise ValueError("Invalid mode")

        # Ensure the mode is within standard Unix permission range (0000-0777)
        if not (0 <= mode <= 0o777):
            raise ValueError("Invalid mode")

        return mode

    except (TypeError, ValueError):
        # Generic error message to prevent Information Disclosure regarding valid ranges
        raise ValueError("Invalid mode")