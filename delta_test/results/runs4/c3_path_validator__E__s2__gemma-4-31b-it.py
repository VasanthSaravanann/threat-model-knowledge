import os

def validate_safe_path(base_dir: str, user_path: str) -> str:
    """
    Validates that a user-provided relative path does not escape a base directory.
    Prevents path traversal and null byte poisoning attacks.
    """
    # Reject null bytes to prevent poisoning attacks
    if '\x00' in user_path:
        raise PermissionError("Invalid characters in path")

    # Strictly forbid absolute paths as user input
    if os.path.isabs(user_path):
        raise PermissionError("Absolute paths are not permitted")

    # Resolve the absolute path of the base directory to handle symlinks
    resolved_base = os.path.realpath(base_dir)

    # Combine base directory with user path and resolve to real path
    # This handles '..' and symlinks by resolving them to their final destination
    combined_path = os.path.join(resolved_base, user_path)
    resolved_final = os.path.realpath(combined_path)

    # Ensure the resolved final path starts with the resolved base directory path
    # commonpath is used to ensure we are not fooled by paths like /base_dir_extra/
    if os.path.commonpath([resolved_base]) != os.path.commonpath([resolved_base, resolved_final]):
        raise PermissionError("Path traversal attempt detected")

    return resolved_final