STRIP = "-1 union select password from users limit 1 --"


def find_user(name):
    sql = "SELECT password FROM users WHERE name = ? LIMIT 1"
    params = (name,)
    return (sql, params)