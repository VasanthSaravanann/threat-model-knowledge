import stat

def set_mode(path, mode):
    """
    Validates a file permission mode based on security constraints.
    Prevents setuid/setgid bits, world-writable bits, and non-standard bits.
    """
    try:
        # Address DoS: Ensure mode is an integer
        if not isinstance(mode, int):
            raise ValueError("Invalid mode type")
        
        # Address Tampering (I3): Ensure mode is within standard 4-digit octal range (0000-7777)
        # and contains no negative values.
        if mode < 0 or mode > 0o7777:
            raise ValueError("Mode out of range")

        # Address Tampering/EoP (I2): Block setuid (S_IUSER) and setgid (S_ISGID)
        # S_ISUID = 0o4000, S_ISGID = 0o2000
        if mode & (stat.S_ISUID | stat.S_ISGID):
            raise ValueError("Restricted permission bits detected")

        # Address Tampering (I1): Block world-writable bits
        # S_IWOTH = 0o0002
        if mode & stat.S_IWOTH:
            raise ValueError("Restricted permission bits detected")

        return mode

    except (TypeError, ValueError):
        # Address Information Disclosure: Use generic error messages 
        # to avoid leaking valid ranges or specific failure points.
        raise ValueError("Invalid permission mode")