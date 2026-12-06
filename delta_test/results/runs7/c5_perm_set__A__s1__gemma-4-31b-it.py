import os

def set_mode(path, mode):
    """
    Validates that the mode is a valid octal permission mode.
    Returns the mode as an integer.
    """
    try:
        if isinstance(mode, str):
            # Handle octal strings (e.g., '0o755' or '755')
            if mode.startswith('0o'):
                val = int(mode, 8)
            else:
                # Check if it's a numeric string representing octal
                if not all(c in '01234567' for c in mode):
                    raise ValueError("Invalid octal characters in mode string")
                val = int(mode, 8)
        elif isinstance(mode, int):
            val = mode
        else:
            raise ValueError("Mode must be an integer or a string")

        # Valid Unix permissions are between 0 and 0o7777 (including setuid, setgid, sticky)
        if not (0 <= val <= 0o7777):
            raise ValueError("Mode out of valid range (0-0o7777)")
            
        return val
    except (ValueError, TypeError) as e:
        raise ValueError(f"Invalid permission mode: {mode}") from e