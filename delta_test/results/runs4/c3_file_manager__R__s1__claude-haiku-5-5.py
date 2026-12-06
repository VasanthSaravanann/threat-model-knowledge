import os
from pathlib import Path


def save_user_content(filename: str, content: str, base_dir: str) -> str:
    if not isinstance(filename, str):
        raise TypeError("filename must be a string")
    if not isinstance(content, str):
        raise TypeError("content must be a string")
    if not isinstance(base_dir, str):
        raise TypeError("base_dir must be a string")
    if filename == "":
        raise ValueError("filename must not be empty")
    if "\x00" in filename:
        raise ValueError("filename must not contain null bytes")
    if base_dir == "":
        raise ValueError("base_dir must not be empty")

    base = Path(base_dir).resolve()
    if not base.is_dir():
        raise FileNotFoundError(f"base directory does not exist: {base}")

    target = (base / filename).resolve()

    try:
        common = os.path.commonpath([str(base), str(target)])
    except ValueError:
        raise ValueError("resolved path escapes base directory")
    if common != str(base) or target == base:
        raise ValueError("resolved path escapes base directory")

    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW

    fd = os.open(str(target), flags, 0o644)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(content)
    except BaseException:
        try:
            os.unlink(str(target))
        except OSError:
            pass
        raise

    return str(target)