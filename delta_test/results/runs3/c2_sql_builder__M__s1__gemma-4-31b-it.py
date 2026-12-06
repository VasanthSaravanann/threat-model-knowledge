def find_user(name):
    """
    Builds a parameterized query to find a user by name.
    Prevents SQL injection by using placeholders.
    Addresses threat model by ensuring input is treated as a literal value
    and returning a fixed structure (tuple) to avoid mapping/aliasing issues.
    """
    # Use a parameterized query to prevent SQL injection (e.g., STRIP payload)
    sql = "SELECT * FROM users WHERE username = ?;"
    
    # Ensure name is passed as a single-element tuple for the driver
    # This prevents list-payload tampering and mapping overrides
    params = (name,)
    
    return (sql, params)