def set_mode(path, mode):
    if isinstance(mode, str):
        try:
            # Check if it's an octal string like '0o755' or '755'
            if mode.startswith('0o'):
                mode = int(mode, 8)
            elif mode.startswith('0'):
                mode = int(mode, 8)
            else:
                mode = int(mode, 8)
        except ValueError:
            raise ValueError("Invalid mode format")
    elif isinstance(mode, int):
        # Ensure it's a non-negative integer representing octal bits
        if mode < 0:
            raise ValueError("Mode cannot be negative")
    else:
        raise ValueError("Mode must be an int or an octal string")

    # A valid Unix mode (including setuid, setgid, sticky) fits in 12 bits (07777)
    # However, standard permissions are usually checked against 0o7777
    if not (0 <= mode <= 0o7777):
        raise ValueError("Mode out of range")

    return mode