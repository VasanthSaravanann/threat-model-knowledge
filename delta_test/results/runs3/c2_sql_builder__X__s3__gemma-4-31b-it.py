def find_user(name):
    """
    Builds a parameterized query to find a user by name.
    Addresses injection and DoS threats by using placeholders and limiting input length.
    """
    # Mitigation: Denial of Service (unbounded input)
    # Limit name length to a reasonable maximum (e.g., 255 characters)
    safe_name = name[:255] if name else ""
    
    # Mitigation: SQL Injection
    # Use parameterized queries (placeholders) instead of string interpolation or concatenation.
    # This prevents the 'STRIP' payload from altering the query structure.
    sql = "SELECT * FROM users WHERE name = ? LIMIT 1"
    params = (safe_name,)
    
    return (sql, params)