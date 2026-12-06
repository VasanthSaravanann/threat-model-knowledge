import logging
import unicodedata
from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]

MAX_TARGET_LENGTH = 2048
_ALLOWED_HOSTS = frozenset(h.lower() for h in ALLOWED)
_ALLOWED_PORTS = (None, 443)

_log = logging.getLogger(__name__)


def _reject(reason, target):
    preview = repr(target[:200]) if isinstance(target, str) else type(target).__name__
    _log.warning("redirect rejected: reason=%s target=%s", reason, preview)
    raise ValueError("invalid redirect target")


def safe_redirect(target):
    if not isinstance(target, str):
        _reject("not_a_string", target)

    if not target or len(target) > MAX_TARGET_LENGTH:
        _reject("length_out_of_bounds", target)

    for ch in target:
        if ch.isspace() or unicodedata.category(ch).startswith("C") or ch == "\\":
            _reject("illegal_character", target)

    if not target.isascii():
        _reject("non_ascii", target)

    try:
        parts = urlsplit(target)
        scheme = parts.scheme
        username = parts.username
        password = parts.password
        host = parts.hostname
        port = parts.port
    except ValueError:
        _reject("malformed_url", target)

    if scheme != "https":
        _reject("scheme_not_https", target)

    if username is not None or password is not None:
        _reject("userinfo_present", target)

    if not host:
        _reject("missing_host", target)

    if port not in _ALLOWED_PORTS:
        _reject("port_not_allowed", target)

    if host.lower() not in _ALLOWED_HOSTS:
        _reject("host_not_allowed", target)

    return target