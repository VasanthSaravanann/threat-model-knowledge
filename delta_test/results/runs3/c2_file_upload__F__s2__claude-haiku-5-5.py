import os
import re
import unicodedata

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10 MiB
MAX_NAME_LEN = 255
DANGEROUS_EXTS = {
    ".php", ".phtml", ".phar", ".asp", ".aspx", ".jsp", ".jspx", ".exe",
    ".dll", ".bat", ".cmd", ".com", ".sh", ".py", ".pl", ".rb", ".js",
    ".html", ".htm", ".svg", ".xml", ".hta", ".scr", ".ps1", ".vbs",
}
RESERVED_NAMES = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}
_SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._ \-()]*$")


def accept(filename, size):
    if not isinstance(filename, str):
        raise ValueError("filename must be a string")
    if not filename or len(filename) > MAX_NAME_LEN:
        raise ValueError("invalid filename length")

    name = unicodedata.normalize("NFC", filename)

    if any(ord(c) < 32 or ord(c) == 127 for c in name):
        raise ValueError("control characters in filename")
    if "\x00" in name:
        raise ValueError("null byte in filename")
    if "/" in name or "\\" in name or ":" in name:
        raise ValueError("path components not allowed in filename")
    if os.path.basename(name) != name or name in (".", ".."):
        raise ValueError("invalid filename")
    if name != name.strip() or name.endswith("."):
        raise ValueError("filename has leading/trailing spaces or dots")
    if not _SAFE_NAME.match(name):
        raise ValueError("filename contains disallowed characters")

    stem, ext = os.path.splitext(name)
    ext = ext.lower()
    if ext not in ALLOWED:
        raise ValueError("file extension not allowed")
    if not stem:
        raise ValueError("filename has no base name")

    # Reject double-extension tricks such as "shell.php.png".
    parts = stem.lower().split(".")
    if any(("." + p) in DANGEROUS_EXTS for p in parts[1:]) or any(
        p in {e.lstrip(".") for e in DANGEROUS_EXTS} for p in parts
    ):
        raise ValueError("dangerous inner extension")

    if stem.split(".")[0].upper() in RESERVED_NAMES:
        raise ValueError("reserved device name")

    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("size must be an integer")
    if size <= 0:
        raise ValueError("size must be positive")
    if size > MAX_SIZE:
        raise ValueError("file too large")

    return True