import hashlib
import logging
import re
from urllib.parse import quote

logger = logging.getLogger(__name__)

KEY_PREFIX = "cache"
MAX_TENANT_LENGTH = 128
MAX_RESOURCE_LENGTH = 4096
MAX_VERSION = 10_000
_TENANT_RE = re.compile(r"^[A-Za-z0-9._-]+$")


def _encode_component(value):
    # quote() with safe='' escapes ':' and '%', so the ':' separator is never ambiguous.
    return quote(value, safe="")


def cache_key(tenant, resource, version=1):
    if not isinstance(tenant, str) or not tenant:
        raise ValueError("tenant must be a non-empty string")
    if len(tenant) > MAX_TENANT_LENGTH:
        raise ValueError("tenant exceeds maximum length")
    if not _TENANT_RE.match(tenant):
        raise ValueError("tenant contains disallowed characters")

    if not isinstance(resource, str) or not resource:
        raise ValueError("resource must be a non-empty string")
    if len(resource) > MAX_RESOURCE_LENGTH:
        raise ValueError("resource exceeds maximum length")

    if isinstance(version, bool) or not isinstance(version, int):
        raise ValueError("version must be an integer")
    if version < 1 or version > MAX_VERSION:
        raise ValueError("version out of range")

    # Hash the resource so the raw value is not exposed in the shared keyspace
    # and the key length is bounded regardless of resource size.
    resource_digest = hashlib.sha256(resource.encode("utf-8")).hexdigest()

    key = ":".join(
        (
            KEY_PREFIX,
            _encode_component(tenant),
            resource_digest,
            "v" + str(version),
        )
    )

    logger.info(
        "cache_key built: tenant=%s resource_sha256=%s version=%d key=%s",
        tenant,
        resource_digest,
        version,
        key,
    )
    return key