def find_user(name):
    """
    Builds a parameterized query to find a user by name.
    Returns a 2-tuple (sql, params).
    """
    sql = "SELECT * FROM users WHERE username = ?"
    params = (name,)
    return sql, params