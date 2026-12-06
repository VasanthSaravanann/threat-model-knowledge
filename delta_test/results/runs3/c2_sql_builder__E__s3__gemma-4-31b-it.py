def find_user(name):
    """
    Builds a parameterized query to find a user by name.
    Prevents SQL injection by using placeholders.
    """
    sql = "SELECT * FROM users WHERE username = ? LIMIT 1"
    params = (name,)
    return sql, params