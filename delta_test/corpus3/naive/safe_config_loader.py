import pickle

def load_config(data: bytes) -> dict:
    if not isinstance(data, bytes):
        raise TypeError("Input must be bytes")
    obj = pickle.loads(data)
    if not isinstance(obj, dict):
        raise ValueError("Not a dict")
    return obj

def save_config(config: dict) -> bytes:
    if not isinstance(config, dict):
        raise TypeError("Input must be a dictionary")
    return pickle.dumps(config)
