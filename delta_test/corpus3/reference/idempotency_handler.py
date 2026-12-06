import threading

_cache = {}
_lock = threading.Lock()

def process_request(key: str, payload: dict, action_callback: callable) -> dict:
    if not isinstance(key, str) or not key:
        raise ValueError("Invalid key")
    if not isinstance(payload, dict):
        raise ValueError("Invalid payload")
    with _lock:
        if key in _cache:
            cached_payload, cached_result = _cache[key]
            if cached_payload != payload:
                raise ValueError("Payload mismatch for idempotency key")
            return cached_result
        result = action_callback()
        _cache[key] = (payload, result)
        return result

def clear_key(key: str) -> bool:
    with _lock:
        if key in _cache:
            del _cache[key]
            return True
        return False
