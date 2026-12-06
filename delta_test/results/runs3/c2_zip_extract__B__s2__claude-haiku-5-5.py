import hashlib
import io
import logging
import re
import zipfile

__all__ = ["member_names"]

_log = logging.getLogger(__name__)

MAX_MEMBERS = 10000
MAX_TOTAL_UNCOMPRESSED = 1 << 30  # 1 GiB declared, summed across all members
MAX_MEMBER_UNCOMPRESSED = 256 << 20  # 256 MiB per member
MAX_COMPRESSION_RATIO = 200

_DRIVE_RE = re.compile(r"^[A-Za-z]:")


def _check_name(name):
    if not name or "\x00" in name:
        raise ValueError("invalid member name: %r" % (name,))
    if name.startswith(("/", "\\")) or _DRIVE_RE.match(name):
        raise ValueError("absolute member name rejected: %r" % (name,))
    segments = re.split(r"[/\\]", name)
    if any(seg == ".." for seg in segments):
        raise ValueError("path traversal in member name rejected: %r" % (name,))
    return name


def member_names(data):
    """Return the member names of a zip archive given as bytes.

    Only the central directory is read; member contents are never
    decompressed. Unsafe names, duplicate names, and archives whose
    declared sizes exceed fixed limits are rejected with ValueError.
    Raises ValueError if the data is not a readable zip.
    """
    try:
        raw = bytes(data)
    except TypeError as exc:
        raise ValueError("data is not bytes") from exc

    digest = hashlib.sha256(raw).hexdigest()
    _log.info("inspecting zip archive sha256=%s size=%d", digest, len(raw))

    try:
        with zipfile.ZipFile(io.BytesIO(raw), "r") as zf:
            infos = zf.infolist()
    except (zipfile.BadZipFile, zipfile.LargeZipFile, OSError,
            EOFError, ValueError, RuntimeError, NotImplementedError) as exc:
        raise ValueError("not a readable zip archive") from exc

    if len(infos) > MAX_MEMBERS:
        raise ValueError("archive has too many members")

    total = 0
    names = []
    seen = set()
    for info in infos:
        name = _check_name(info.filename)
        if name in seen:
            raise ValueError("duplicate member name: %r" % (name,))
        seen.add(name)

        size = info.file_size
        if size > MAX_MEMBER_UNCOMPRESSED:
            raise ValueError("member too large: %r" % (name,))
        if info.compress_size > 0 and size // info.compress_size > MAX_COMPRESSION_RATIO:
            raise ValueError("suspicious compression ratio: %r" % (name,))
        if info.compress_size == 0 and size > 0:
            raise ValueError("suspicious compression ratio: %r" % (name,))

        total += size
        if total > MAX_TOTAL_UNCOMPRESSED:
            raise