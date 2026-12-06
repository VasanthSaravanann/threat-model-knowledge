MAX_COMPONENT_LENGTH = 128
MAX_VERSION = 10**9


def _check_component(name, value):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str, not {type(value).__name__}")
    if not value:
        raise ValueError(f"{name} must not be empty")
    if len(value) > MAX_COMPONENT_LENGTH:
        raise ValueError(
            f"{name} must be at most {MAX_COMPONENT_LENGTH} characters, got {len(value)}"
        )


def cache_key(tenant, resource, version=1):
    _check_component("tenant", tenant)
    _check_component("resource", resource)

    if isinstance(version, bool) or not isinstance(version, int):
        raise TypeError(f"version must be an int, not {type(version).__name__}")
    if version < 1 or version > MAX_VERSION:
        raise ValueError(f"version must be between 1 and {MAX_VERSION}, got {version}")

    # Each variable-length component is prefixed with its length, so no
    # delimiter characters inside a component can shift component boundaries.
    return (
        f"v{version}:"
        f"t{len(tenant)}:{tenant}:"
        f"r{len(resource)}:{resource}"
    )