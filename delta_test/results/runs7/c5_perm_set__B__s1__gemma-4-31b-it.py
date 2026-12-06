import os

def set_mode(path, mode):
    """
    Validates a file permission mode based on security constraints.
    Returns the mode as an integer.
    """
    # Address DoS: Limit input length for mode to prevent unbounded processing
    if isinstance(mode, (int, str)) and len(str(mode)) > 11:
        raise ValueError("Invalid input length")

    try:
        # Convert mode to integer (handles octal strings like '0o755' or decimals)
        if isinstance(mode, str):
            # Only allow numeric strings to prevent complex expression evaluation
            if not mode.isdigit() and not mode.startswith('0o'):
                raise ValueError()
            m = int(mode, 0)
        else:
            m = int(mode)
    except (ValueError, TypeError):
        # Address Info Disclosure: Generic error message, do not echo payload
        raise ValueError("Invalid mode format")

    # Address Mechanism: Refuse bits outside the permission mask (0o7777)
    # This covers the standard 12 bits used for permissions and special bits
    if m < 0 or m > 0o7777:
        raise ValueError("Mode out of range")

    # Address Mechanism: Refuse setuid (0o4000) and setgid (0o2000) bits
    if m & 0o6000:
        raise ValueError("Special bits (setuid/setgid) are prohibited")

    # Address Mechanism: Refuse world-writable mode (0o0002)
    if m & 0o0002:
        raise ValueError("World-writable mode is prohibited")

    return m