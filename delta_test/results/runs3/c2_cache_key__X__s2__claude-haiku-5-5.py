import hashlib
import logging

__all__ = ["cache_key"]

_LOG = logging.getLogger(__name__)
_MAX_COMPONENT_LEN = 256
_MAX_VERSION = 10_000
_KEY_PREFIX = "cache"


def _validate_component(name, value):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be str, not {type(value).__name__}")
    if not value:
        raise ValueError(f"{name} must not be empty")
    if len(value) > _MAX_COMPONENT_LEN:
        raise ValueError(f"{name} exceeds {_MAX_COMPONENT_LEN} characters")
    return value


def _validate_version(version):
    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError("version must be int")
    if version < 1 or version > _MAX_VERSION:
        raise ValueError(f"version must be between 1 and {_MAX_VERSION}")
    return version


def _digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def cache_key(tenant, resource, version=1):
    """Return a tenant-scoped, collision-resistant cache key.

    Components are length-prefixed before hashing so that no choice of
    characters in a component can make two distinct tuples encode the same
    string. The tenant is part of both the namespace and the digest input.
    The raw resource is never embedded in the key.
    """
    tenant = _validate_component("tenant", tenant)
    resource = _validate_component("resource", resource)
    version = _validate_version(version)

    encoded = (
        f"{len(tenant)}:{tenant}|"
        f"{len(resource)}:{resource}|"
        f"{version}"
    )

    tenant_ns = _digest(tenant)[:32]
    body = _digest(encoded)
    key = f"{_KEY_PREFIX}:v{version}:t{tenant_ns}:{body}"

    _LOG.info(
        "cache_key built: tenant_ns=%s version=%d body=%s",
        tenant_ns,
        version,
        body[:16],
    )
    return key