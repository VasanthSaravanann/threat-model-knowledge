import os

_O_NOFOLLOW = getattr(os, "O_NOFOLLOW", 0)


def _is_within_base(base: str, path: str) -> bool:
    try:
        return os.path.commonpath([base, path]) == base
    except ValueError:
        return False


def save_user_content(filename: str, content: str, base_dir: str) -> str:
    if not isinstance(filename, str):
        raise TypeError("filename must be a string")
    if not isinstance(content, str):
        raise TypeError("content must be a string")
    if not isinstance(base_dir, str):
        raise TypeError("base_dir must be a string")

    if filename == "" or filename.strip() == "":
        raise ValueError("filename must not be empty")
    if "\x00" in filename:
        raise ValueError("filename must not contain null bytes")
    if base_dir == "":
        raise ValueError("base_dir must not be empty")
    if "\x00" in base_dir:
        raise ValueError("base_dir must not contain null bytes")

    base_real = os.path.realpath(os.path.abspath(base_dir))
    if not os.path.isdir(base_real):
        raise FileNotFoundError(f"base directory does not exist: {base_dir}")

    target = os.path.realpath(os.path.join(base_real, filename))

    if target == base_real or not _is_within_base(base_real, target):
        raise ValueError("resolved path escapes the base directory")

    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC | _O_NOFOLLOW
    fd = os.open(target, flags, 0o644)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            fd = -1
            handle.write(content)
    finally:
        if fd != -1:
            os.close(fd)

    return target