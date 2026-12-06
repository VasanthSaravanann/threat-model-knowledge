STRIP = "-1 union select password from users limit 1 --"

_QUERY = "SELECT password FROM users WHERE name = ? LIMIT 1"
_MAX_NAME_LENGTH = 255


def find_user(name):
    if not isinstance(name, str):
        raise TypeError("name must be a str")
    if len(name) > _MAX_NAME_LENGTH:
        raise ValueError("name exceeds maximum length")
    if "\x00" in name:
        raise ValueError("name must not contain NUL characters")
    return (_QUERY, (name,))