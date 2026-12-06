import os

def set_mode(path, mode):
    """
    Validates a file permission mode and returns it as an integer.
    Addresses threat model:
    - Tampering: Strict type checking for int.
    - DoS: Avoids processing huge strings by enforcing int type.
    - EoP: Explicitly forbids setuid (0o4000) and setgid (0o2000) bits.
    - Info Disclosure: Generic error message.
    """
    # Path is not used for filesystem operations here, but we ensure it's a string
    # to prevent downstream type-confusion if this were part of a larger pipeline.
    if not isinstance(path, (str, bytes, os.PathLike)):
        raise ValueError("Invalid path type")

    # Tampering/DoS: Ensure mode is strictly an integer to avoid string parsing overhead
    if not isinstance(mode, int):
        raise ValueError("Invalid mode")

    # Elevation of Privilege: Block setuid (0o4000) and setgid (0o2000)
    # Mask 0o6000 checks for both setuid and setgid bits.
    if mode & 0o6000:
        raise ValueError("Invalid mode")

    # Validate mode is within standard Unix permission range (0000 to 7777)
    # Although we blocked setuid/gid, we ensure it doesn't exceed 4 octal digits.
    if not (0 <= mode <= 0o7777):
        raise ValueError("Invalid mode")

    return mode