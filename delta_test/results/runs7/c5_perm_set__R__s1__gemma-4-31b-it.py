import stat

def set_mode(path, mode):
    """
    Validates a file permission mode.
    
    Args:
        path: The path to the file (unused, but required by spec).
        mode: The mode to validate (can be int or octal string).
    
    Returns:
        The validated mode as an integer.
        
    Raises:
        ValueError: If the mode is invalid or violates security constraints.
    """
    try:
        if isinstance(mode, str):
            # Handle octal strings like '0644' or '644'
            val = int(mode, 8)
        else:
            val = int(mode)
    except (ValueError, TypeError):
        raise ValueError("Mode must be an integer or an octal string")

    # 1. Refuse bits outside the permission mask (0o7777)
    # Permission mask includes setuid, setgid, sticky, and rwx for user, group, others.
    if val < 0 or val > 0o7777:
        raise ValueError("Mode contains bits outside the valid permission mask")

    # 2. Refuse setuid (S_ISUID) and setgid (S_ISGID) bits
    # S_ISUID = 0o4000, S_ISGID = 0o2000
    if val & (stat.S_ISUID | stat.S_ISGID):
        raise ValueError("setuid and setgid bits are not allowed")

    # 3. Refuse world-writable mode
    # S_IWOTH = 0o0002
    if val & stat.S_IWOTH:
        raise ValueError("World-writable mode is not allowed")

    return val