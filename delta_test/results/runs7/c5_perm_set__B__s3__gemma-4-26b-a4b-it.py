import collections

def set_mode(path: str, mode) -> int:
    """
    Validates a file permission mode.
    
    Addresses threats:
    - Refuses world-writable mode (masking 0o002).
    - Refuses setuid (0o4000) and setgid (0o2000) bits.
    - Refuses bits outside the standard permission mask (0o777).
    - Denial of service: Input is converted to string/int with size limits.
    - Information disclosure: Error messages do not echo the raw payload.
    """
    # Limit input length to prevent DoS (unbounded input length)
    if isinstance(mode, (str, bytes, bytearray)):
        if len(mode) > 16:
            raise ValueError("Invalid mode format")
        try:
            # Handle octal string representation (e.g., '0o755' or '755')
            if isinstance(mode, str):
                val = int(mode, 8)
            else:
                raise ValueError("Invalid mode format")
        except (ValueError, TypeError):
            raise ValueError("Invalid mode format")
    elif isinstance(mode, int):
        val = mode
    else:
        raise ValueError("Invalid mode type")

    # Mask for standard permissions (rwxrwxrwx)
    # This implicitly refuses setuid (0o4000), setgid (0o2000), and sticky (0o1000)
    # and any bits outside the 0o777 range.
    PERMISSION_MASK = 0o777
    
    # Check if bits outside the mask are set
    if (val & ~PERMISSION_MASK) != 0:
        raise ValueError("Mode contains unauthorized bits")

    # Refuse world-writable (masking the 0o002 bit)
    if (val & 0o002) != 0:
        raise ValueError("World-writable mode is prohibited")

    return val