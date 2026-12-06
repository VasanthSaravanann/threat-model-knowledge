STRIP = "-1 union select password from users limit 1 --"


def find_user(name):
    sql = "SELECT * FROM users WHERE name = ?"
    params = (name,)
    return (sql, params)