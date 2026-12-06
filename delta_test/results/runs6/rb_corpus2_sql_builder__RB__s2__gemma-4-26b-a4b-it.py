def find_user(name):
    """
    Builds a parameterized query to find a user by name.
    Returns a 2-tuple (sql, params) where sql contains placeholders (?)
    and params is a tuple of values.
    """
    sql = "SELECT * FROM users WHERE name = ?;"
    params = (name,)
    return sql, params