def find_user(name):
    sql = "SELECT * FROM users WHERE name = ?"
    params = (name,)
    return (sql, params)