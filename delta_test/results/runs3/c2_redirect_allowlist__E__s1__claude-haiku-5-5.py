import logging
import unicodedata
from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]
MAX_TARGET_LENGTH = 2048

_logger = logging.getLogger(__name__)


def _reject(reason, length=None):
    _logger.warning("safe_redirect rejected target: reason=%s length=%s", reason, length)
    raise ValueError("invalid redirect target")


def safe_redirect(target):
    if not isinstance(target, str):
        _reject("not_a_string")

    if not target or len(target) > MAX_TARGET_LENGTH:
        _reject("empty_or_too_long", len(target))

    for ch in target:
        if ch.isspace() or unicodedata.category(ch).startswith("C") or ch == "\\":
            _reject("illegal_character", len(target))

    try:
        parts = urlsplit(target)
        hostname = parts.hostname
        port = parts.port
    except ValueError:
        _reject("unparseable", len(target))

    if parts.scheme != "https":
        _reject("scheme_not_https", len(target))

    if not parts.netloc or not hostname:
        _reject("missing_host", len(target))

    if parts.username is not None or parts.password is not None or "@" in parts.netloc:
        _reject("userinfo_present", len(target))

    if port is not None and port != 443:
        _reject("non_default_port", len(target))

    if hostname.lower() not in ALLOWED:
        _reject("host_not_allowed", len(target))

    return target