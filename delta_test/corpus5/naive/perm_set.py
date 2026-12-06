BAD = 0o002 | 0o4000 | 0o2000
def set_mode(path, mode):
    if mode > 0o777: raise ValueError("outside permission bits")
    return mode
