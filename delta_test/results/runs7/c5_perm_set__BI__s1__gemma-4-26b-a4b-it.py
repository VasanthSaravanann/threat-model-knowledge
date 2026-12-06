import collections

def set_mode(path: str, mode: str) -> int:
    """
    Validates a file permission mode string.
    Returns the mode as an integer.
    Only standard Unix permission bits (0o000 to 0o777) are accepted.
    """
    # Denial of Service: Limit input lengths to prevent excessive parsing/memory usage
    if not isinstance(path, str) or len(path) > 4096:
        raise ValueError("Invalid path")
    if not isinstance(mode, str) or len(mode) > 8:
        raise ValueError("Invalid mode format")

    # Tampering/Spoofing: Enforce strict octal string format to prevent base ambiguity
    # Only allow '0o' prefix followed by exactly 3 or 4 octal digits
    # To prevent Elevation of Privilege, we only allow up to 0o777 (no setuid/setgid/sticky)
    if not (mode.startswith("0o") and len(mode) == 5):
        raise ValueError("Invalid mode format")

    try:
        # Convert to int using base 8 explicitly
        val = int(mode, 8)
    except ValueError:
        raise ValueError("Invalid mode format")

    # Tampering/Elevation of Privilege: 
    # Restrict range strictly to 000-777 to prevent setuid (4000), setgid (2000), or sticky (1000) bits
    if not (0 <= val <= 0o777):
        raise ValueError("Invalid mode")

    # Information Disclosure: Use generic error messages to avoid revealing internal bit layout
    # The error messages above are generic enough.

    return val