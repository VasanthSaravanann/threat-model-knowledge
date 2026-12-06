def set_mode(path, mode):
    if isinstance(mode, str):
        raise ValueError("Mode must be an integer, not a string.")
    
    if not isinstance(mode, int):
        raise ValueError("Mode must be an integer.")
    
    if mode < 0:
        raise ValueError("Mode cannot be negative.")
    
    if mode > 0o7777:
        raise ValueError("Mode exceeds maximum allowed value (0o7777).")
        
    return mode