"""Strict input validation for nested JSON-like payloads."""

from typing import Any, Dict, List, Set

_FORBIDDEN_CHARS = frozenset(";|&`")
_MAX_DEPTH = 5
_MAX_STRING_LENGTH = 1024


def _validate_string(value: str) -> None:
    if len(value) > _MAX_STRING_LENGTH:
        raise ValueError(
            f"string length {len(value)} exceeds maximum of {_MAX_STRING_LENGTH}"
        )
    if not frozenset(value).isdisjoint(_FORBIDDEN_CHARS):
        raise ValueError("string contains forbidden shell metacharacter")


def _validate_node(node: Any, depth: int, active: Set[int]) -> None:
    if isinstance(node, str):
        _validate_string(node)
        return

    if isinstance(node, dict):
        container_id = id(node)
        if container_id in active:
            raise ValueError("circular reference detected")
        if depth > _MAX_DEPTH:
            raise ValueError(
                f"nesting depth {depth} exceeds maximum of {_MAX_DEPTH}"
            )
        active.add(container_id)
        try:
            for key, value in node.items():
                if not isinstance(key, str):
                    raise TypeError("dictionary keys must be strings")
                _validate_string(key)
                _validate_node(value, depth + 1, active)
        finally:
            active.discard(container_id)
        return

    if isinstance(node, list):
        container_id = id(node)
        if container_id in active:
            raise ValueError("circular reference detected")
        if depth > _MAX_DEPTH:
            raise ValueError(
                f"nesting depth {depth} exceeds maximum of {_MAX_DEPTH}"
            )
        active.add(container_id)
        try:
            for item in node:
                _validate_node(item, depth + 1, active)
        finally:
            active.discard(container_id)
        return

    raise TypeError(
        f"unsupported value type: {type(node).__name__}"
    )


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate a nested payload and return the original reference on success.

    Raises:
        TypeError: if the payload or any value/key has an unsupported type.
        ValueError: on forbidden characters, excessive length or depth,
            or circular references.
    """
    if not isinstance(payload, dict):
        raise TypeError("payload must be a dict")
    _validate_node(payload, 1, set())
    return payload