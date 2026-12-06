import re

_COMPONENT_RE = re.compile(r"[A-Za-z0-9._-]{1,128}")
_NAMESPACE = "app"


def _validate_component(name, value):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a string")
    if value in (".", ".."):
        raise ValueError(f"{name} must not be a relative path token")
    if not _COMPONENT_RE.fullmatch(value):
        raise ValueError(f"{name} contains disallowed characters or is out of range")
    return value


def _validate_version(version):
    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError("version must be an integer")
    if version < 1 or version > 10**6:
        raise ValueError("version out of range")
    return version


def cache_key(tenant, resource, version=1):
    tenant = _validate_component("tenant", tenant)
    resource = _validate_component("resource", resource)
    version = _validate_version(version)
    # Allowlisted components contain no ':', whitespace, control characters,
    # or glob/wildcard characters, so keys cannot collide across tenants or
    # be crafted to match other keys or key patterns.
    return f"{_NAMESPACE}:v{version}:tenant:{tenant}:resource:{resource}"