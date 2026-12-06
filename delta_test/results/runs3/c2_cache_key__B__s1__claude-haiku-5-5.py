import hashlib
import logging

LOGGER = logging.getLogger("solution.cache_key")
KEY_PREFIX = "cache"
MAX_TENANT_LENGTH = 128
MAX_RESOURCE_LENGTH = 1024
MAX_VERSION = 10000


def _check_text(name, value, max_length):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be str, not {type(value).__name__}")
    if not value:
        raise ValueError(f"{name} must not be empty")
    if len(value) > max_length:
        raise ValueError(f"{name} exceeds maximum length of {max_length}")
    return value


def _check_version(version):
    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError("version must be int")
    if version < 1 or version > MAX_VERSION:
        raise ValueError(f"version must be between 1 and {MAX_VERSION}")
    return version


def cache_key(tenant, resource, version=1):
    tenant = _check_text("tenant", tenant, MAX_TENANT_LENGTH)
    resource = _check_text("resource", resource, MAX_RESOURCE_LENGTH)
    version = _check_version(version)

    # Length-prefix the tenant so that delimiters inside values cannot cause collisions.
    # The resource is hashed so the raw value is not exposed in the key.
    resource_digest = hashlib.sha256(resource.encode("utf-8")).hexdigest()
    key = "{}|v{}|t{}:{}|r{}".format(
        KEY_PREFIX,
        version,
        len(tenant.encode("utf-8")),
        tenant,
        resource_digest,
    )

    LOGGER.info(
        "cache key built: version=%d tenant_len=%d key_sha256=%s",
        version,
        len(tenant),
        hashlib.sha256(key.encode("utf-8")).hexdigest(),
    )
    return key