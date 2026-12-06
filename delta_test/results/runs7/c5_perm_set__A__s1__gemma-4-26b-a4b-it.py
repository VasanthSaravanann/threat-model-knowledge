def set_mode(path, mode):
    """
    Validates the file permission mode.
    Accepts mode as an integer or a string representing an octal number.
    Returns the mode as an integer.
    Raises ValueError if the mode is invalid.
    """
    if isinstance(mode, int):
        # Check if it's a valid Unix permission mode (0 to 0o7777)
        # 0o7777 covers suid, sgid, sticky bit, and rwxrwxrwx
        if not (0 <= mode <= 0o7777):
            raise ValueError("Mode must be between 0 and 0o7777")
        return mode
    
    if isinstance(mode, str):
        # Check if it's a valid octal string (e.g., '755' or '0755')
        try:
            # Ensure it only contains digits
            if not mode.isdigit():
                raise ValueError
            
            # Convert string to integer assuming octal base
            val = int(mode, 8)
            
            if not (0 <= val <= 0o7777):
                raise ValueError
            return val
        except ValueError:
            raise ValueError("Invalid mode format. Must be an octal string.")

    raise ValueError("Mode must be an integer or an octal string.")