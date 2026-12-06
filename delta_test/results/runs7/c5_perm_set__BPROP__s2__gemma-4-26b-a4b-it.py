def set_mode(path, mode):
    """
    Validates a file permission mode.
    
    Security considerations addressed:
    - Prevents setuid (04000), setgid (02000), and sticky (01000) bits to mitigate Tampering/EoP.
    - Prevents world-writable bits (00002) to mitigate Tampering.
    - Restricts mode to standard 3-digit octal (000-777) to prevent extra bits/I3.
    - Uses type checking to prevent DoS from non-integer inputs.
    - Uses generic error messages to prevent Information Disclosure.
    """
    if not isinstance(mode, int):
        raise ValueError("Invalid mode")

    # Check if mode is within the standard 0o777 range (no special bits allowed)
    # This implicitly handles setuid, setgid, sticky, and extra bits.
    if not (0 <= mode <= 0o777):
        raise ValueError("Invalid mode")

    # Check for world-writable bits (the last octal digit must not have the 2 bit set)
    # mode & 0o002 checks if the 'others' write bit is set.
    if mode & 0o002:
        raise ValueError("Invalid mode")

    return mode