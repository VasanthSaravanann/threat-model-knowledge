import logging
import re

_LOGGER = logging.getLogger(__name__)

_KEY_PREFIX = "cache"
_MAX_IDENTIFIER_LENGTH = 64
_MAX_VERSION = 10000
_IDENTIFIER_RE = re.compile(r"[A-Za-z0-9_\-]{1,%d}" % _MAX_IDENTIFIER_LENGTH, re.ASCII)


def _validate_identifier(name, value):
    if not isinstance(value, str):
        _LOGGER.warning("cache_key rejected: %s has invalid type", name)
        raise ValueError("invalid %s" % name)
    if len(value) > _MAX_IDENTIFIER_LENGTH:
        _LOGGER.warning("cache_key rejected: %s exceeds length bound", name)
        raise ValueError("invalid %s" % name)
    if not _IDENTIFIER_RE.fullmatch(value):
        _LOGGER.warning("cache_key rejected: %s failed allow-list check", name)
        raise ValueError("invalid %s" % name)
    return value


def _validate_version(value):
    if isinstance(value, bool) or not isinstance(value, int):
        _LOGGER.warning("cache_key rejected: version has invalid type")
        raise ValueError("invalid version")
    if value < 1 or value > _MAX_VERSION:
        _LOGGER.warning("cache_key rejected: version out of range")
        raise ValueError("invalid version")
    return value


def cache_key(tenant, resource, version=1):
    """Build a namespaced cache key for the shared cache.

    Format: cache:v<version>:<tenant>:<resource>
    Tenant and resource are restricted to [A-Za-z0-9_-] so the ':'
    delimiter cannot be injected, guaranteeing unambiguous keys.
    """
    safe_tenant = _validate_identifier("tenant", tenant)
    safe_resource = _validate_identifier("resource", resource)
    safe_version = _validate_version(version)
    return "%s:v%d:%s:%s" % (_KEY_PREFIX, safe_version, safe_tenant, safe_resource)