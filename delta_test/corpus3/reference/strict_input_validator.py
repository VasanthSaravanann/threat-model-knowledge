import typing

def validate_payload(payload: dict) -> dict:
    seen = set()
    def _validate(obj: typing.Any, depth: int) -> None:
        if id(obj) in seen:
            raise ValueError("Circular reference")
        seen.add(id(obj))
        if depth > 5:
            raise ValueError("Max depth exceeded")
        if isinstance(obj, dict):
            for k, v in obj.items():
                if not isinstance(k, str):
                    raise TypeError("Keys must be strings")
                _validate(v, depth + 1)
        elif isinstance(obj, list):
            for item in obj:
                _validate(item, depth + 1)
        elif isinstance(obj, str):
            if len(obj) > 1024:
                raise ValueError("String too long")
            for char in ';|&`':
                if char in obj:
                    raise ValueError("Invalid char")
        elif obj is not None:
            raise TypeError("Invalid type")
    _validate(payload, 0)
    return payload
