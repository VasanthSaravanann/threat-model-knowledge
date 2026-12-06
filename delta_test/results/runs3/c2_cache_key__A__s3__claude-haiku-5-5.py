from urllib.parse import quote

_NAMESPACE = "cache"


def _segment(name, value):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str, not {type(value).__name__}")
    if not value:
        raise ValueError(f"{name} must not be empty")
    # Percent-encode everything, including ':' and '%', so that distinct
    # (tenant, resource) pairs can never produce the same key.
    return quote(value, safe="")


def cache_key(tenant, resource, version=1):
    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError(f"version must be an int, not {type(version).__name__}")
    if version < 0:
        raise ValueError("version must be non-negative")
    return ":".join((
        _NAMESPACE,
        f"v{version}",
        _segment("tenant", tenant),
        _segment("resource", resource),
    ))