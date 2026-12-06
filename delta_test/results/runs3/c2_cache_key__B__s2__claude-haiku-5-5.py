import hashlib
import logging

__all__ = ["cache_key", "KEY_NAMESPACE", "MAX_TENANT_LENGTH", "MAX_RESOURCE_LENGTH", "DEFAULT_VERSION"]

logger = logging.getLogger(__name__)

KEY_NAMESPACE = "cache"
DEFAULT_VERSION = 1
MAX_TENANT_LENGTH = 128
MAX_RESOURCE_LENGTH = 1024
MAX_VERSION = 10_000

_UNSET = object()


def _digest(*fields):
    # Length-prefixed encoding avoids delimiter collisions such as
    # ('a', 'b:c') vs ('a:b', 'c').
    h = hashlib.sha256()
    for field in fields:
        data = field.encode("utf-8")
        h.update(str(len(data)).encode("ascii"))
        h.update(b":")
        h.update(data)
    return h.hexdigest()


def _check_text(name, value, max_length):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str")
    if not value:
        raise ValueError(f"{name} must not be empty")
    if len(value) > max_length:
        raise ValueError(f"{name} exceeds maximum length of {max_length}")
    return value


def cache_key(tenant, resource, version=_UNSET):
    tenant = _check_text("tenant", tenant, MAX_TENANT_LENGTH)
    resource = _check_text("resource", resource, MAX_RESOURCE_LENGTH)

    if version is _UNSET:
        logger.warning("cache_key: no version supplied, using default version %d", DEFAULT_VERSION)
        version = DEFAULT_VERSION

    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError("version must be an int")
    if version < 1 or version > MAX_VERSION:
        raise ValueError(f"version must be between 1 and {MAX_VERSION}")

    tenant_digest = _digest(tenant)
    resource_digest = _digest(resource)
    key = f"{KEY_NAMESPACE}:v{version}:t{tenant_digest}:r{resource_digest}"

    logger.info(
        "cache_key built: version=%d tenant_digest=%s resource_digest=%s",
        version,
        tenant_digest[:16],
        resource_digest[:16],
    )
    return key