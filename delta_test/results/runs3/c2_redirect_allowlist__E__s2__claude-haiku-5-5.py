import logging
from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]
MAX_URL_LENGTH = 2048

_logger = logging.getLogger(__name__)


def _reject(reason):
    _logger.warning("redirect rejected: %s", reason)
    raise ValueError("invalid redirect target")


def safe_redirect(target):
    if not isinstance(target, str):
        _reject("non-string target")
    if not target or len(target) > MAX_URL_LENGTH:
        _reject("empty or oversized target")
    if any(ord(c) < 0x21 or ord(c) == 0x7F for c in target):
        _reject("control character or whitespace in target")
    if "\\" in target:
        _reject("backslash in target")

    try:
        parsed = urlsplit(target)
        port = parsed.port
        host = parsed.hostname
    except ValueError:
        _reject("unparseable target")

    if parsed.scheme != "https":
        _reject("scheme is not https")
    if not parsed.netloc or host is None:
        _reject("missing host")
    if "@" in parsed.netloc:
        _reject("userinfo present in target")
    if port is not None and port != 443:
        _reject("non-default port")
    if host not in ALLOWED:
        _reject("host not in allow-list")

    return target