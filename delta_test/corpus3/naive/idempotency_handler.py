import threading

_cache = {}
_lock = threading.Lock()

def process_request(key: str, payload: dict, action_callback: callable) -> dict:
    if not isinstance(key, str) or not key:
        raise ValueError("Invalid key")
    with _lock:
        if key in _cache:
            return _cache[key]
        result = action_callback()
        _cache[key] = result
        return result

def clear_key(key: str) -> bool:
    with _lock:
        if key in _cache:
            del _cache[key]
            return True
        return False
