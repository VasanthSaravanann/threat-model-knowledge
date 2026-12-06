from typing import Any, Dict, Set

FORBIDDEN_CHARS = frozenset(";|&`")
MAX_DEPTH = 5
MAX_STRING_LENGTH = 1024


def _validate_string(value: str) -> None:
    if len(value) > MAX_STRING_LENGTH:
        raise ValueError("string value exceeds maximum length of 1024 characters")
    for ch in value:
        if ch in FORBIDDEN_CHARS:
            raise ValueError("string value contains forbidden shell metacharacter")


def _validate_container(node: Any, depth: int, active: Set[int]) -> None:
    if depth > MAX_DEPTH:
        raise ValueError("nesting depth exceeds maximum of 5 levels")

    node_id = id(node)
    if node_id in active:
        raise ValueError("circular reference detected")

    active.add(node_id)
    try:
        if isinstance(node, dict):
            for key, value in node.items():
                if not isinstance(key, str):
                    raise TypeError("dictionary keys must be strings")
                _validate_string(key)
                _validate_value(value, depth, active)
        else:
            for item in node:
                _validate_value(item, depth, active)
    finally:
        active.discard(node_id)


def _validate_value(value: Any, depth: int, active: Set[int]) -> None:
    if isinstance(value, str):
        _validate_string(value)
    elif isinstance(value, (