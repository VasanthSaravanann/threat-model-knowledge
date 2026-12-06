import logging
import re

__all__ = ["cache_key"]

_logger = logging.getLogger(__name__)

_MAX_COMPONENT_LEN = 64
_MAX_KEY_LEN = 200
_MAX_VERSION = 10_000
_COMPONENT_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
_KEY_PREFIX = "cache"


def _refuse(reason, **fields):
    details = " ".join(f"{k}={v!r}" for k, v in fields.items())
    _logger.warning("cache_key refused: %s %s", reason, details)


def _normalize_component(name, value):
    if not isinstance(value, str):
        _refuse("non-string component", field=name, type=type(value).__name__)
        raise TypeError(f"{name} must be a string")

    normalized = value.strip().casefold()

    if not normalized:
        _refuse("empty component", field=name)
        raise ValueError(f"{name} must not be empty")

    if len(normalized) > _MAX_COMPONENT_LEN:
        _refuse("component too long", field=name, length=len(normalized))
        raise ValueError(f"{name} exceeds {_MAX_COMPONENT_LEN} characters")

    if not _COMPONENT_RE.fullmatch(normalized):
        _refuse("invalid component characters", field=name, value=value)
        raise ValueError(f"{name} contains disallowed characters")

    return normalized


def _normalize_version(version):
    if isinstance(version, bool) or not isinstance(version, int):
        _refuse("non-integer version", type=type(version).__name__)
        raise TypeError("version must be an integer")

    if version < 1 or version > _MAX_VERSION:
        _refuse("version out of range", version=version)
        raise ValueError(f"version must be between 1 and {_MAX_VERSION}")

    return version


def cache_key(tenant, resource, version=1):
    tenant_part = _normalize_component("tenant", tenant)
    resource_part = _normalize_component("resource", resource)
    version_part = _normalize_version(version)

    key = f"{_KEY_PREFIX}:v{version_part}:{tenant_part}:{resource_part}"

    if len(key) > _MAX_KEY_LEN:
        _refuse("key too long", length=len(key))
        raise ValueError(f"cache key exceeds {_MAX_KEY_LEN} characters")

    return key