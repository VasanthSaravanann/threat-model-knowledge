from typing import Any

_MAX_DEPTH = 5
_MAX_STRING_LENGTH = 1024
_FORBIDDEN_CHARS = frozenset({";", "|", "&", "`"})


def _validate_string(value: str) -> None:
    if len(value) > _MAX_STRING_LENGTH:
        raise ValueError("string exceeds maximum length")
    for ch in value:
        if ch in _FORBIDDEN_CHARS:
            raise ValueError("string contains forbidden shell metacharacter")


def _validate_value(value: Any, depth: int, active: set) -> None:
    if isinstance(value, str):
        _validate_string(value)
    elif isinstance(value, (dict, list)):