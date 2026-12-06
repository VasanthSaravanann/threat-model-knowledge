import os

def set_mode(path, mode):
    """
    Validates a file permission mode and returns it as an integer.
    Accepts integers (e.g., 0o755) or strings (e.g., '755').
    """
    if isinstance(mode, int):
        # Check if it's within the valid range for Unix permissions (0 to 0o777)
        if 0 <= mode <= 0o777:
            return mode
    elif isinstance(mode, str):
        try:
            # Try parsing as octal string
            val = int(mode, 8)
            if 0 <= val <= 0o777:
                return val
        except ValueError:
            pass
            
    raise ValueError(f"Invalid permission mode: {mode}. Mode must be an octal integer between 0 and 0o777.")