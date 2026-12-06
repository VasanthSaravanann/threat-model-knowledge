def set_mode(path, mode):
    if not isinstance(mode, int) or isinstance(mode, bool):
        raise ValueError("Mode must be an integer.")
    if mode < 0:
        raise ValueError("Mode cannot be negative.")
    if mode > 0o7777:
        raise ValueError("Mode exceeds 0o7777.")
    return mode