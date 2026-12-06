import os


class FileManagerError(Exception):
    """Raised when content cannot be saved safely."""


def _validate_filename(filename):
    if not isinstance(filename, str):
        raise ValueError("filename must be a string")
    if filename == "" or filename.strip() == "":
        raise ValueError("filename must not be empty")
    if "\x00" in filename:
        raise ValueError("filename must not contain null bytes")


def _validate_base_dir(base_dir):
    if not isinstance(base_dir, str):
        raise ValueError("base_dir must be a string")
    if base_dir == "" or "\x00" in base_dir:
        raise ValueError("base_dir is invalid")


def _is_within(base, target):
    try:
        common = os.path.commonpath([base, target])
    except ValueError:
        return False
    return common == base and target != base


def save_user_content(filename: str, content: str, base_dir: str) -> str:
    _validate_filename(filename)
    _validate_base_dir(base_dir)
    if not isinstance(content, str):
        raise ValueError("content must be a string")

    try:
        os.makedirs(base_dir, exist_ok=True)
    except OSError as exc:
        raise FileManagerError(f"cannot create base directory: {exc}") from exc

    base_real = os.path.realpath(os.path.abspath(base_dir))
    if not os.path.isdir(base_real):
        raise FileManagerError("base_dir is not a directory")

    candidate = os.path.join(base_real, filename)
    target = os.path.realpath(os.path.abspath(candidate))

    if not _is_within(base_real, target):
        raise ValueError("resulting path escapes base_dir")

    if os.path.isdir(target):
        raise FileManagerError("target path is a directory")

    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW

    try:
        fd = os.open(target, flags, 0o640)
    except OSError as exc:
        raise FileManagerError(f"cannot open target file: {exc}") from exc

    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
    except OSError as exc:
        try:
            os.remove(target)
        except OSError:
            pass
        raise FileManagerError(f"cannot write target file: {exc}") from exc

    return target