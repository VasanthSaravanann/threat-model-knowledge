import os

def set_mode(path, mode):
    """
    Validates a file permission mode and returns it as an integer.
    Addresses threat model:
    - Tampering/DoS: Strict type checking and length limits for inputs.
    - EoP: Explicitly forbids setuid (0o4000) and setgid (0o2000) bits.
    - Information Disclosure: Generic error messages.
    """
    # Path validation to prevent basic spoofing/injection strings
    if not isinstance(path, str) or len(path) > 4096:
        raise ValueError("Invalid path")

    # Tampering/DoS: Ensure mode is an int or a reasonably sized string/octal
    if isinstance(mode, str):
        if len(mode) > 10:
            raise ValueError("Invalid mode")
        try:
            # Handle octal strings (e.g., '0o755' or '755')
            mode = int(mode, 8) if mode.isdigit() or mode.startswith('0o') else int(mode)
        except ValueError:
            raise ValueError("Invalid mode")
    elif not isinstance(mode, int):
        raise ValueError("Invalid mode")

    # Elevation of Privilege: Block setuid (0o4000) and setgid (0o2000) bits
    # Mask 0o7000 captures suid, sgid, and sticky bits. 
    # Specifically blocking 0o2000 and 0o4000.
    if mode & 0o6000:
        raise ValueError("Invalid mode")

    # Ensure mode is within standard Unix permission range (0000 - 7777)
    if not (0 <= mode <= 0o7777):
        raise ValueError("Invalid mode")

    return mode