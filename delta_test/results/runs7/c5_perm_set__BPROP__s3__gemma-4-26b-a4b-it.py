def set_mode(path, mode):
    """
    Validates a file permission mode.
    
    Constraints addressed:
    - No setuid, setgid, or sticky bits (prevents I2/privilege escalation/tampering).
    - No world-writable bits (prevents I1/tampering).
    - No extra/undefined bits (prevents I3/tampering).
    - Generic error messages (prevents information disclosure).
    - Type checking (prevents DoS).
    """
    if not isinstance(mode, int):
        raise ValueError("Invalid mode")

    # A valid mode under these constraints must be within [0o000, 0o774]
    # 0o777 (rwxrwxrwx) is disallowed because world-writable (0o002) is forbidden.
    # The highest allowed bits are 0o774 (rwxrwxr--) to ensure no world-write.
    # We also must ensure no setuid (0o4000), setgid (0o2000), or sticky (0o1000) bits.
    
    # Mask for all bits up to 0o777 (standard rwxrwxrwx)
    # If any bit above 0o777 is set, it's an "extra bit" violation.
    if mode < 0 or mode > 0o777:
        raise ValueError("Invalid mode")

    # Check for setuid (0o4000), setgid (0o2000), sticky (0o1000)
    # Since we checked mode > 0o777 above, these are implicitly covered,
    # but we explicitly check the 12-bit range to be safe.
    if mode & 0o7000:
        raise ValueError("Invalid mode")

    # Check for world-writable (0o002)
    if mode & 0o002:
        raise ValueError("Invalid mode")

    return mode