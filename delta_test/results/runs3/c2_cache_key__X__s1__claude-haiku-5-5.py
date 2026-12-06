import hashlib
import logging

__all__ = ["cache_key"]

_log = logging.getLogger(__name__)

_MAX_COMPONENT_LENGTH = 256
_MAX_VERSION = 10_000
_NAMESPACE = "cache"


def _validate_component(name, value):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str, not {type(value).__name__}")
    if not value:
        raise ValueError(f"{name} must not be empty")
    if len(value) > _MAX_COMPONENT_LENGTH:
        raise ValueError(
            f"{name} exceeds maximum length of {_MAX_COMPONENT_LENGTH} characters"
        )
    return value


def _validate_version(version):
    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError(f"version must be an int, not {type(version).__name__}")
    if not 1 <= version <= _MAX_VERSION:
        raise ValueError(f"version must be between 1 and {_MAX_VERSION}")
    return version


def _digest(name, value):
    # Length-prefixed, domain-separated hashing: each component is hashed on
    # its own, so the ':' separator cannot cause ambiguous joins, and the
    # fixed-length digest keeps the overall key size bounded. Hashing also
    # avoids embedding raw resource identifiers in the shared cache keyspace.
    payload = f"{name}\x1f{len(value)}\x1f{value}".encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def cache_key(tenant, resource, version=1):
    """Build an unambiguous, bounded, tenant-scoped cache key.

    The key has the form:
        cache:v<version>:<tenant-digest>:<resource-digest>
    """
    tenant = _validate_component("tenant", tenant)
    resource = _validate_component("resource", resource)
    version = _validate_version(version)

    tenant_d = _digest("tenant", tenant)
    resource_d = _digest("resource", resource)
    key = f"{_NAMESPACE}:v{version}:{tenant_d}:{resource_d}"

    # Record key construction for auditability without logging raw values.
    _log.info(
        "cache_key built: version=%d tenant_digest=%s resource_digest=%s",
        version,
        tenant_d[:16],
        resource_d[:16],
    )
    return key