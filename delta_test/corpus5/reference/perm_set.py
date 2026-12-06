BAD = 0o002 | 0o4000 | 0o2000
def set_mode(path, mode):
    if isinstance(mode, bool) or not isinstance(mode, int):
        raise TypeError("mode must be int")
    if mode > 0o777:
        raise ValueError("outside permission bits")
    if mode & BAD:
        raise ValueError("world-writable or setuid/setgid")
    return mode
