import logging
import re

_logger = logging.getLogger(__name__)

_COMPONENT_RE = re.compile(r"\A[A-Za-z0-9_.\-]{1,64}\Z")
_MAX_VERSION = 9999
_KEY_PREFIX = "cache"
_MAX_KEY_LENGTH = 256


def _validate_component(name, value):
    if not isinstance(value, str):
        _logger.warning("cache_key rejected: %s has invalid type", name)
        raise ValueError(f"{name} must be a string")
    if not _COMPONENT_RE.match(value):
        _logger.warning("cache_key rejected: %s failed validation", name)
        raise ValueError(f"{name} is not a valid identifier")
    return value


def _validate_version(version):
    if isinstance(version, bool) or not isinstance(version, int):
        _logger.warning("cache_key rejected: version has invalid type")
        raise ValueError("version must be an integer")
    if version < 1 or version > _MAX_VERSION:
        _logger.warning("cache_key rejected: version out of range")
        raise ValueError("version out of range")
    return version


def cache_key(tenant, resource, version=1):
    """Build a namespaced cache key for the shared cache.

    Components are restricted to an allow-list of characters that excludes
    the ':' delimiter, so distinct (tenant, resource, version) tuples always
    map to distinct keys.
    """
    tenant = _validate_component("tenant", tenant)
    resource = _validate_component("resource", resource)
    version = _validate_version(version)

    key = f"{_KEY_PREFIX}:v{version}:{tenant}:{resource}"
    if len(key) > _MAX_KEY_LENGTH:
        _logger.warning("cache_key rejected: key length exceeds limit")
        raise ValueError("cache key too long")
    return key