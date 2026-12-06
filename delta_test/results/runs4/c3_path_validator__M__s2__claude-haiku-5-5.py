import os


def validate_safe_path(base_dir: str, user_path: str) -> str:
    """
    Resolve user_path relative to base_dir and return its absolute, real path.

    Raises:
        TypeError: if either argument is not a string.
        ValueError: if user_path is empty, contains a null byte, or resolves
            to the base directory itself (which would mask a failed write).
        PermissionError: if user_path is absolute or drive-qualified, or if
            the resolved path (after following symlinks and '..') lies outside
            base_dir.

    Size limits, write attribution, and content-free error reporting are
    enforced by the calling write layer, not by this path validator.
    """
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise TypeError("base_dir and user_path must be strings")

    # Null bytes can truncate paths at the OS/C-library layer; reject outright.
    # The message does not echo the input.
    if "\x00" in user_path or "\x00" in base_dir:
        raise ValueError("path contains a null byte")

    if not os.path.isabs(base_dir):
        raise ValueError("base_dir must be an absolute path")

    if user_path.strip() == "":
        raise ValueError("path must not be empty")

    # Strictly forbid absolute paths and drive-qualified paths as user input.
    if (
        os.path.isabs(user_path)
        or user_path.startswith(("/", "\\"))
        or os.path.splitdrive(user_path)[0] != ""
    ):
        raise PermissionError("absolute paths are not permitted")

    # Resolve the base directory itself, following any symlinks in it.
    real_base = os.path.realpath(base_dir)

    # realpath resolves '..' and symlinks, including for not-yet-existing
    # components, so the result reflects where a write would actually land.
    candidate = os.path.realpath(os.path.join(real_base, user_path))

    try:
        common = os.path.commonpath([real_base, candidate])
    except ValueError:
        # Raised when paths are on different drives (Windows).
        raise PermissionError("path escapes the base directory")

    if common != real_base:
        raise PermissionError("path escapes the base directory")

    # An input such as "" , ".", or "sub/.." resolves to the base itself.
    # Writing there would overwrite nothing and hide a failure, so reject it.
    if candidate == real_base:
        raise ValueError("path must refer to an entry inside the base directory")

    return candidate