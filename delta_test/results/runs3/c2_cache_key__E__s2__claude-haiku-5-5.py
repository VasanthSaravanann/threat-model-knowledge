import logging
import re

__all__ = ["cache_key"]

_LOGGER = logging.getLogger(__name__)

_KEY_PREFIX = "ck"
_MAX_TENANT_LEN = 64
_MAX_RESOURCE_LEN = 128
_MIN_VERSION = 1
_MAX_VERSION = 10000

# Allow-lists: the ':' separator can never appear in components, so keys are unambiguous.
_TENANT_RE = re.compile(r"[a-z0-9][a-z0-9_-]{0,63}", re.ASCII)
_RESOURCE_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.\-]{0,127}", re.ASCII)


def _deny(reason):
    # Audit the denial without echoing untrusted input or any secret material.
    _LOGGER.warning("cache_key denied: %s", reason)
    raise ValueError("invalid cache key input")


def cache_key(tenant, resource, version=1):
    """Build a namespaced cache key of the form ck:v<version>:<tenant>:<resource>."""
    if not isinstance(tenant, str) or not isinstance(resource, str):
        _deny("non-string component")

    if len(tenant) > _MAX_TENANT_LEN or _TENANT_RE.fullmatch(tenant) is None:
        _deny("tenant failed allow-list")

    if len(resource) > _MAX_RESOURCE_LEN or _RESOURCE_RE.fullmatch(resource) is None:
        _deny("resource failed allow-list")

    # bool is a subclass of int; reject it explicitly.
    if isinstance(version, bool) or not isinstance(version, int):
        _deny("version not an integer")

    if not (_MIN_VERSION <= version <= _MAX_VERSION):
        _deny("version out of range")

    return f"{_KEY_PREFIX}:v{version}:{tenant}:{resource}"