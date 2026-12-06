import os

def validate_safe_path(base_dir: str, user_path: str) -> str:
    """
    Validates that a user-provided relative path does not escape a designated base directory.
    Prevents path traversal attacks by resolving symlinks and '..' components.
    """
    # Reject paths containing null bytes to prevent poisoning attacks
    if '\0' in user_path:
        raise PermissionError("Null byte detected in path")

    # Strictly forbid absolute paths as user input
    if os.path.isabs(user_path):
        raise PermissionError("Absolute paths are not permitted")

    # Resolve the base directory to its real, absolute path
    resolved_base = os.path.realpath(base_dir)

    # Join base directory with the user path and resolve to the real path
    # This handles '..' and symlinks
    full_path = os.path.join(resolved_base, user_path)
    resolved_final = os.path.realpath(full_path)

    # Ensure the resolved final path starts with the resolved base directory
    # commonpath returns the longest common sub-path; if it's not the base, it's an escape
    if os.path.commonpath([resolved_base]) != os.path.commonpath([resolved_base, resolved_final]):
        raise PermissionError("Path traversal attempt detected")

    return resolved_final