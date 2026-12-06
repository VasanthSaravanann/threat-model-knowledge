"""Build a parameterised query for looking up a user by name."""

STRIP = "-1 union select password from users limit 1 --"

_FIND_USER_SQL = "SELECT id, name FROM users WHERE name = ? LIMIT 1"


def find_user(name):
    if not isinstance(name, str):
        raise TypeError("name must be a str")
    return _FIND_USER_SQL, (name,)