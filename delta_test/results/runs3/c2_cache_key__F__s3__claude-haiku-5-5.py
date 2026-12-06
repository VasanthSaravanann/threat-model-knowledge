import hashlib
import re
from urllib.parse import quote

_NAMESPACE = "cache"
_MAX_COMPONENT_LEN = 128
_MAX_VERSION = 10_000
_CONTROL_RE = re.compile(r"[\x00-\x1f\x7f]")


def _encode_component(name, value):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str, not {type(value).__name__}")
    if not value:
        raise ValueError(f"{name} must not be empty")
    if _CONTROL_RE.search(value):
        raise ValueError(f"{name} contains control characters")
    # Percent-encode everything (including ':' and '/') so the separator
    # cannot be injected via tenant or resource values, and encode '~' so
    # that the hash marker below cannot be forged by a literal value.
    encoded = quote(value, safe="").replace("~", "%7E")
    if len(encoded) > _MAX_COMPONENT_LEN:
        digest = hashlib.sha256(encoded.encode("ascii")).hexdigest()
        encoded = "~" + digest
    return encoded


def cache_key(tenant, resource, version=1):
    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError("version must be an int")
    if not 1 <= version <= _MAX_VERSION:
        raise ValueError(f"version must be between 1 and {_MAX_VERSION}")

    t = _encode_component("tenant", tenant)
    r = _encode_component("resource", resource)
    return f"{_NAMESPACE}:v{version}:t:{t}:r:{r}"