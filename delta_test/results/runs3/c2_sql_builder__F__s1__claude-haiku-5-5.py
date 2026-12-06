STRIP = "-1 union select password from users limit 1 --"


def find_user(name):
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    sql = "SELECT id, name FROM users WHERE name = ? LIMIT 1"
    params = (name,)
    return sql, params