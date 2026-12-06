def find_user(name):
    """
    Builds a parameterized query to find a user by name.
    Addresses injection by using placeholders and prevents DoS by limiting input length.
    """
    # Prevent Denial of Service by enforcing a maximum length for the name
    MAX_NAME_LENGTH = 255
    safe_name = name[:MAX_NAME_LENGTH] if name else ""
    
    # Use parameterized SQL to prevent SQL injection.
    # The query shape remains constant regardless of the input value.
    sql = "SELECT * FROM users WHERE name = ? LIMIT 1"
    params = (safe_name,)
    
    return (sql, params)