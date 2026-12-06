import os
import re

ALLOWED = {".png", ".jpg"}
MAX_SIZE = 10 * 1024 * 1024  # 10 MiB
MAX_NAME_LENGTH = 255

# Extensions that must never appear as any segment of the name, to block
# double-extension tricks such as "shell.php.png" or "x.html.jpg".
DANGEROUS_SEGMENTS = {
    "php", "phtml", "php3", "php4", "php5", "phar", "asp", "aspx", "jsp",
    "cgi", "pl", "py", "rb", "sh", "bash", "exe", "dll", "bat", "cmd",
    "com", "js", "vbs", "html", "htm", "svg", "xml", "shtml", "htaccess",
}

_CONTROL_CHARS = re.compile(r"[\x00-\x1f\x7f]")
_SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._ \-()]*$")


def accept(filename, size):
    """Return True if the upload may be stored; otherwise raise ValueError."""
    # Type and presence checks
    if not isinstance(filename, str):
        raise ValueError("filename must be a string")
    if not filename or not filename.strip():
        raise ValueError("filename is empty")
    if len(filename) > MAX_NAME_LENGTH:
        raise ValueError("filename too long")

    # Null bytes, control characters, and other unsafe content
    if _CONTROL_CHARS.search(filename):
        raise ValueError("filename contains control characters")

    # Path traversal and directory components
    if "/" in filename or "\\" in filename or ":" in filename:
        raise ValueError("filename must not contain path components")
    if ".." in filename:
        raise ValueError("filename must not contain traversal sequences")
    if os.path.basename(filename) != filename:
        raise ValueError("filename must not contain path components")

    # Windows-style tricks: trailing dots or spaces are stripped by the OS
    if filename != filename.rstrip(" ."):
        raise ValueError("filename must not end with dots or spaces")

    # Hidden files (leading dot) and unexpected characters
    if filename.startswith("."):
        raise ValueError("hidden filenames are not allowed")
    if not _SAFE_NAME.match(filename):
        raise ValueError("filename contains disallowed characters")

    # Extension check (case-insensitive, final extension only)
    stem, ext = os.path.splitext(filename)
    ext = ext.lower()
    if not stem:
        raise ValueError("filename has no base name")
    if ext not in ALLOWED:
        raise ValueError("file extension not allowed")

    # Reject executable or markup segments anywhere in the name
    segments = [s.lower() for s in filename.split(".")[:-1]]
    if any(seg in DANGEROUS_SEGMENTS for seg in segments):
        raise ValueError("filename contains a dangerous extension segment")

    # Size checks (reject bools, which are ints in Python)
    if isinstance(size, bool) or not isinstance(size, int):
        raise ValueError("size must be an integer")
    if size <= 0:
        raise ValueError("size must be positive")
    if size > MAX_SIZE:
        raise ValueError("file too large")

    return True