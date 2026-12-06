import hashlib

MAX_COMPONENT_LENGTH = 80
MAX_VERSION = 2**31 - 1
KEY_PREFIX = "v"


def _validate_component(value, name):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str, not {type(value).__name__}")
    if not value:
        raise ValueError(f"{name} must not be empty")
    for ch in value:
        if ord(ch) <= 32 or ord(ch) == 127:
            raise ValueError(f"{name} contains whitespace or control characters")
    return value


def _encode_component(value, marker):
    # Length-prefixed encoding: the explicit length makes component
    # boundaries independent of any delimiter characters in the values.
    raw = f"{len(value)}.{value}"
    if len(raw) <= MAX_COMPONENT_LENGTH:
        return marker + raw
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    return marker + "h" + digest


def cache_key(tenant, resource, version=1):
    tenant = _validate_component(tenant, "tenant")
    resource = _validate_component(resource, "resource")

    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError(f"version must be an int, not {type(version).__name__}")
    if version < 0 or version > MAX_VERSION:
        raise ValueError(f"version must be between 0 and {MAX_VERSION}")

    tenant_part = _encode_component(tenant, "t")
    resource_part = _encode_component(resource, "r")

    return f"{KEY_PREFIX}{version}|{tenant_part}|{resource_part}"