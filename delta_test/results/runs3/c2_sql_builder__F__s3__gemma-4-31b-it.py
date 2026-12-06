def find_user(name):
    sql = "SELECT * FROM users WHERE username = ?"
    params = (name,)
    return (sql, params)