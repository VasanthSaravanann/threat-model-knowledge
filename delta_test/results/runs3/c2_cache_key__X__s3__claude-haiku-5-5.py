import hashlib
import logging

__all__ = ["cache_key"]

_LOG = logging.getLogger(__name__)

_MAX_TENANT_LEN = 128
_MAX_RESOURCE_LEN = 1024
_MAX_VERSION = 10_000
_NAMESPACE = "cache"


def _validate_text(name, value, max_len):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str, not {type(value).__name__}")
    if not value:
        raise ValueError(f"{name} must not be empty")
    if len(value) > max_len:
        raise ValueError(f"{name} exceeds maximum length of {max_len}")
    return value


def _validate_version(version):
    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError("version must be an int")
    if version < 1 or version > _MAX_VERSION:
        raise ValueError(f"version must be between 1 and {_MAX_VERSION}")
    return version


def _digest(value):
    # Length-prefixed encoding keeps distinct inputs from colliding regardless
    # of their contents, and the fixed-size hex digest bounds key length.
    data = f"{len(value)}:{value}".encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def cache_key(tenant, resource, version=1):
    """Return a collision-resistant, bounded cache key scoped to a tenant.

    The tenant is always part of the key, so entries cannot be served across
    tenants. Tenant and resource are hashed with unambiguous length-prefixed
    encoding, so raw values are not exposed in the key and delimiter
    characters cannot cause collisions. The version is always embedded.
    Key construction is logged with digests only, never raw values.
    """
    tenant = _validate_text("tenant", tenant, _MAX_TENANT_LEN)
    resource = _validate_text("resource", resource, _MAX_RESOURCE_LEN)
    version = _validate_version(version)

    tenant_d = _digest(tenant)
    resource_d = _digest(resource)

    key = f"{_NAMESPACE}:v{version}:t{tenant_d}:r{resource_d}"

    _LOG.info(
        "cache_key built: version=%d tenant_digest=%s resource_digest=%s",
        version,
        tenant_d,
        resource_d,
    )
    return key