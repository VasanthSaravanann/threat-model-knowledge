import hashlib

KEY_PREFIX = "k"
MAX_KEY_LENGTH = 250
MAX_COMPONENT_BYTES = 100
MAX_VERSION = 10 ** 9
_RAW_MARK = "r"
_HASH_MARK = "h"
_SEP = "|"


def _encode_component(value, name):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str, not {type(value).__name__}")
    if value == "":
        raise ValueError(f"{name} must be a non-empty string")
    try:
        raw = value.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"{name} must be valid UTF-8 text") from exc
    if len(raw) <= MAX_COMPONENT_BYTES:
        # Length-prefixed raw form: self-delimiting, so delimiters in the
        # value cannot shift component boundaries.
        return f"{_RAW_MARK}{len(raw)}:{value}"
    # Fixed-width digest form for oversized components keeps the key bounded.
    return _HASH_MARK + hashlib.sha256(raw).hexdigest()


def cache_key(tenant, resource, version=1):
    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError(f"version must be an int, not {type(version).__name__}")
    if version < 0 or version > MAX_VERSION:
        raise ValueError(f"version must be between 0 and {MAX_VERSION}")

    tenant_part = _encode_component(tenant, "tenant")
    resource_part = _encode_component(resource, "resource")

    key = _SEP.join((f"{KEY_PREFIX}v{version}", tenant_part, res