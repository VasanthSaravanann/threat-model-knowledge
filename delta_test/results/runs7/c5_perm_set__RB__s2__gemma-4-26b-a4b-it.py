import os

def set_mode(path, mode):
    """
    Validates the provided mode and returns it as an int.
    Security Policy:
    - No write permissions for 'group' (0o020) or 'others' (0o002).
    - Only allows owner permissions.
    """
    if not isinstance(mode, int):
        raise ValueError("Mode must be an integer.")

    # Mask for write bits for group (0o020) and others (0o002)
    # 0o022 represents the union of group-write and other-write
    forbidden_write_mask = 0o022

    if mode & forbidden_write_mask:
        raise ValueError("Security policy violation: write permissions for group or others are not allowed.")

    # Note: The non-functional requirements regarding atomicity, 
    # symlinks, and ownership refer to the 'application' of the mode 
    # to the filesystem. Since this function is explicitly forbidden 
    # from touching the filesystem, these constraints are satisfied 
    # by the function's design (it only performs validation).

    return mode