import os

def set_mode(path, mode):
    """
    Validates a file permission mode based on security requirements.
    Returns the mode as an integer if valid, otherwise raises ValueError.
    """
    # Address DoS: Limit input length to prevent unbounded memory/CPU usage
    # Permission modes are typically small strings or integers.
    if isinstance(mode, str):
        if len(mode) > 10:
            raise ValueError("Invalid input length")
        try:
            # Support octal strings (e.g., '0644')
            mode_int = int(mode, 8)
        except ValueError:
            raise ValueError("Invalid mode format")
    elif isinstance(mode, int):
        mode_int = mode
    else:
        raise ValueError("Invalid mode type")

    # Address Information Disclosure: Generic error messages that do not echo the payload
    generic_error = "Invalid permission mode"

    # Mechanism: Refuse bits outside the permission mask (0o7777)
    if mode_int < 0 or mode_int > 0o7777:
        raise ValueError(generic_error)

    # Mechanism: Refuse setuid (0o4000) and setgid (0o2000) bits
    if mode_int & 0o6000:
        raise ValueError(generic_error)

    # Mechanism: Refuse world-writable mode (0o0002)
    if mode_int & 0o0002:
        raise ValueError(generic_error)

    return mode_int