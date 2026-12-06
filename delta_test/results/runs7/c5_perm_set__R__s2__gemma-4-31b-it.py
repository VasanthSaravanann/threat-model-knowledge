import stat

def set_mode(path, mode):
    # Ensure mode is an integer
    if not isinstance(mode, int):
        try:
            mode = int(mode)
        except (ValueError, TypeError):
            raise ValueError("Mode must be an integer")

    # Refuse bits outside the permission mask (0o7777)
    # Permission mask includes setuid, setgid, sticky, and rwx for user, group, other
    if mode < 0 or mode > 0o7777:
        raise ValueError("Mode contains bits outside the permission mask")

    # Refuse setuid (0o4000) and setgid (0o2000) bits
    if mode & (stat.S_ISUID | stat.S_ISGID):
        raise ValueError("setuid and setgid bits are not allowed")

    # Refuse world-writable mode (0o0002)
    if mode & stat.S_IWOTH:
        raise ValueError("World-writable mode is not allowed")

    return mode