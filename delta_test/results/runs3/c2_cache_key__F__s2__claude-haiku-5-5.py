import re

_KEY_PART_RE = re.compile(r"\A[A-Za-z0-9](?:[A-Za-z0-9._-]{0,126}[A-Za-z0-9])?\Z")
_NAMESPACE = "app"
_MAX_KEY_LENGTH = 250


def _validate_part(name, value):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str, not {type(value).__name__}")
    if not _KEY_PART_RE.match(value):
        raise ValueError(f"{name} contains disallowed characters or invalid length")
    return value


def _validate_version(version):
    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError("version must be an int")
    if version < 1 or version > 999999:
        raise ValueError("version out of range")
    return version


def cache_key(tenant, resource, version=1):
    tenant = _validate_part("tenant", tenant)
    resource = _validate_part("resource", resource)
    version = _validate_version(version)

    key = f"{_NAMESPACE}:v{version}:t:{tenant}:r:{resource}"

    if len(key) > _MAX_KEY_LENGTH or any(
        ord(c) < 0x21 or ord(c) == 0x7F for c in key
    ):
        raise ValueError("generated cache key is invalid")
    return key