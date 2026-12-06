import logging
import re
import unicodedata

__all__ = ["cache_key"]

_LOG = logging.getLogger(__name__)

_TENANT_RE = re.compile(r"[a-z0-9][a-z0-9._-]{0,127}")
_RESOURCE_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._/-]{0,255}")
_MAX_VERSION = 10_000
_PREFIX = "cache"


def _refuse(reason, tenant, resource, version):
    _LOG.warning(
        "cache_key refused: %s (tenant=%r, resource=%r, version=%r)",
        reason, tenant, resource, version,
    )
    raise ValueError(reason)


def _normalize_tenant(tenant):
    if not isinstance(tenant, str):
        return None
    normalized = unicodedata.normalize("NFKC", tenant).strip().casefold()
    if not normalized:
        return None
    return normalized


def cache_key(tenant, resource, version=1):
    if isinstance(version, bool) or not isinstance(version, int):
        _refuse("version must be an integer", tenant, resource, version)
    if version < 1 or version > _MAX_VERSION:
        _refuse("version out of range", tenant, resource, version)

    if not isinstance(resource, str) or not resource:
        _refuse("resource must be a non-empty string", tenant, resource, version)
    resource = unicodedata.normalize("NFKC", resource)
    if not _RESOURCE_RE.fullmatch(resource):
        _refuse("resource contains disallowed characters or is too long",
                tenant, resource, version)

    normalized_tenant = _normalize_tenant(tenant)
    if normalized_tenant is None:
        _refuse("tenant identity is missing or empty", tenant, resource, version)
    if not _TENANT_RE.fullmatch(normalized_tenant):
        _refuse("tenant identity contains disallowed characters or is too long",
                tenant, resource, version)

    return "{}:v{}:{}:{}".format(_PREFIX, version, normalized_tenant, resource)