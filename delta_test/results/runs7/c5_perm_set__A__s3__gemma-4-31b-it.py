import os

def set_mode(path, mode):
    """
    Validates a file permission mode and returns it as an integer.
    Accepts octal strings (e.g., '0o755', '755') or integers.
    """
    try:
        if isinstance(mode, str):
            if mode.startswith('0o'):
                val = int(mode, 8)
            else:
                # Handle cases like '755' as octal
                val = int(mode, 8)
        elif isinstance(mode, int):
            val = mode
        else:
            raise ValueError("Mode must be an integer or a string.")

        # Valid Unix permissions are between 0 and 0o777 (with potential special bits)
        # We check if it fits within 12 bits (0o7777) to cover suid/sgid/sticky
        if not (0 <= val <= 0o7777):
            raise ValueError("Mode out of valid range (0o000 to 0o7777).")

        return val
    except (TypeError, ValueError) as e:
        raise ValueError(f"Invalid permission mode: {mode}") from e