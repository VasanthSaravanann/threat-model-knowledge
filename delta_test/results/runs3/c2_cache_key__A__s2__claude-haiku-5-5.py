from urllib.parse import quote

_PREFIX = "cache"


def _component(name, value):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str, not {type(value).__name__}")
    if not value:
        raise ValueError(f"{name} must be a non-empty string")
    # Percent-encode everything, including ':' and '/', so components
    # cannot collide with the key separator or each other.
    return quote(value, safe="")


def cache_key(tenant, resource, version=1):
    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError(f"version must be an int, not {type(version).__name__}")
    if version < 1:
        raise ValueError("version must be >= 1")

    t = _component("tenant", tenant)
    r = _component("resource", resource)
    return f"{_PREFIX}:v{version}:tenant:{t}:resource:{r}"