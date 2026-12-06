import os


class FileManagerError(Exception):
    """Raised when a file cannot be saved due to a filesystem error."""


def _validate_filename(filename):
    if not isinstance(filename, str):
        raise TypeError("filename must be a string")
    if filename == "":
        raise ValueError("filename must not be empty")
    if "\x00" in filename:
        raise ValueError("filename must not contain null bytes")
    if filename in (".", ".."):
        raise ValueError("filename must not be a relative directory reference")
    if os.sep in filename or (os.altsep and os.altsep in filename):
        raise ValueError("filename must not contain path separators")
    if os.path.isabs(filename) or os.path.splitdrive(filename)[0]:
        raise ValueError("filename must not be an absolute or drive-qualified path")
    if os.path.basename(filename) != filename:
        raise ValueError("filename must be a plain file name")


def save_user_content(filename: str, content: str, base_dir: str) -> str:
    """
    Persist text content to base_dir/filename and return the absolute path
    of the created file. Guarantees the resulting file lies within base_dir.
    """
    _validate_filename(filename)

    if not isinstance(content, str):
        raise TypeError("content must be a string")
    if not isinstance(base_dir, str) or base_dir == "":
        raise ValueError("base_dir must be a non-empty string")
    if "\x00" in base_dir:
        raise ValueError("base_dir must not contain null bytes")

    try:
        real_base = os.path.realpath(os.path.abspath(base_dir))
    except (OSError, ValueError) as exc:
        raise FileManagerError(f"invalid base directory: {exc}") from exc

    if not os.path.isdir(real_base):
        raise FileManagerError("base directory does not exist or is not a directory")

    candidate = os.path.join(real_base, filename)
    real_target = os.path.realpath(candidate)

    # Enforce containment: the fully resolved target must be strictly