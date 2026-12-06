import sqlite3

def find_user(name):
    """
    Builds a parameterized query to find a user by name.
    Addresses security threats by using placeholders, 
    limiting input length, and avoiding dynamic SQL construction.
    """
    # Mitigation: Denial of Service - Limit input length to prevent 
    # excessively large queries or memory exhaustion.
    MAX_NAME_LENGTH = 255
    safe_name = name[:MAX_NAME_LENGTH] if name else ""

    # Mitigation: SQL Injection - Use parameterized query placeholders (?) 
    # instead of interpolation or concatenation. 
    # The query shape remains constant regardless of the input value.
    sql = "SELECT id, username, email FROM users WHERE username = ? LIMIT 1"
    params = (safe_name,)

    return (sql, params)