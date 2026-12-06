def find_user(name):
    """
    Builds a parameterized query to find a user by name.
    The value 'name' is bound as a parameter to prevent SQL injection.
    """
    sql = "SELECT id, username FROM users WHERE username = ?"
    params = (name,)
    return (sql, params)