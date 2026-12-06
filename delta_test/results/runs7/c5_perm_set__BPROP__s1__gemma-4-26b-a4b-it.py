def set_mode(path, mode):
    if not isinstance(mode, int):
        raise ValueError("Invalid mode type")
    
    if not (0 <= mode <= 0o7777):
        raise ValueError("Invalid mode range")

    # Security: Prevent setuid (0o4000), setgid (0o2000), and sticky bit (0o1000)
    # to address Tampering/Elevation of Privilege threats.
    # Also prevents extra bits to address Tampering (I3).
    if mode & 0o7000:
        raise ValueError("Invalid mode bits")

    # Security: Prevent world-writable bits (0o002) to address Tampering (I1).
    if mode & 0o002:
        raise ValueError("Invalid mode bits")

    return mode