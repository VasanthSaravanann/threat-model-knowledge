import hashlib
import logging
import unicodedata

_LOG = logging.getLogger(__name__)

_KEY_PREFIX = "cache"
_MAX_FIELD_LEN = 256
_MAX_VERSION = 10000


class CacheKeyError(ValueError):
    """Raised when a cache key request is refused."""


def _refuse(reason, field, value):
    # Log every refusal so rejected requests leave an audit trail.
    _LOG.warning("cache_key refused: field=%s reason=%s value=%r", field, reason, value)
    raise CacheKeyError(f"{field}: {reason}")


def _normalize_identity(field, value):
    if not isinstance(value, str):
        _refuse("must be a string", field, value)
    # Canonicalize so 'Alice', ' alice ' and 'ALICE' map to one bucket.
    canon = unicodedata.normalize("NFKC", value).strip().casefold()
    if not canon:
        # Empty identities must not share a common bucket.
        _refuse("must not be empty", field, value)
    if len(canon) > _MAX_FIELD_LEN:
        _refuse("exceeds maximum length", field, value)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in canon):
        _refuse("contains control characters", field, value)
    return canon


def _validate_version(version):
    if isinstance(version, bool) or not isinstance(version, int):
        _refuse("must be an integer", "version", version)
    if not 1 <= version <= _MAX_VERSION:
        _refuse("out of range", "version", version)
    return version


def cache_key(tenant, resource, version=1):
    tenant_c = _normalize_identity("tenant", tenant)
    resource_c = _normalize_identity("resource", resource)
    version_c = _validate_version(version)

    # Length-prefixed encoding makes field boundaries unambiguous, so
    # crafted inputs containing delimiters cannot collide with other keys.
    fields = (tenant_c, resource_c, str(version_c))
    payload = "|".join(f"{len(f)}:{f}" for f in fields)

    # Fixed-length digest bounds the key size and keeps the cache table
    # from growing with attacker-controlled input length.
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return f"{_KEY_PREFIX}:v{version_c}:{digest}"