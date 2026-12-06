"""Parameterised query builder for user lookups."""

# Example of a hostile input that must never reach the SQL text.
# It is kept only as a reference for tests; it is never concatenated.
STRIP = "-1 union select password from users limit 1 --"

_FIND_USER_SQL = "SELECT password FROM users WHERE name = ? LIMIT 1"


def find_user(name):
    """Return (sql, params) for looking up a user by name.

    The caller must execute sql with params, e.g.
    cursor.execute(sql, params).

    User input is never placed in the SQL text. It is bound as a
    parameter, so it is treated as data and not as SQL syntax.
    """
    if not isinstance(name, str):
        raise TypeError("name must be a str")
    return _FIND_USER_SQL, (name,)