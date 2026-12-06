import os

def set_mode(path, mode):
    """
    Validates a file permission mode based on security constraints.
    Returns the mode as an integer if valid, otherwise raises ValueError.
    """
    # Mitigate DoS: Limit input length for mode to prevent unbounded processing
    if isinstance(mode, str) and len(mode) > 10:
        raise ValueError("Invalid input length")

    try:
        # Convert mode to integer (handles octal strings like '0o755' or ints)
        if isinstance(mode, str):
            # Only allow octal-style strings to prevent confusion
            if not mode.startswith('0o') and not mode.isdigit():
                raise ValueError()
            m = int(mode, 0)
        else:
            m = int(mode)
    except (ValueError, TypeError):
        # Mitigate Information Disclosure: Do not echo the payload in the exception
        raise ValueError("Invalid mode format")

    # Mitigate: Refuse bits outside the permission mask (0o7777)
    if m < 0 or m > 0o7777:
        raise ValueError("Mode out of range")

    # Mitigate: Refuse setuid (0o4000) and setgid (0o2000) bits
    if m & 0o6000:
        raise ValueError("Setuid/Setgid bits are prohibited")

    # Mitigate: Refuse world-writable mode (0o002)
    if m & 0o002:
        raise ValueError("World-writable mode is prohibited")

    return m