import sqlite3

def find_user(name):
    """
    Builds a parameterized query to find a user by name.
    Prevents SQL injection by using placeholders.
    Addresses threat model by ensuring input is treated as a single 
    value (param) rather than a structural element of the query.
    """
    # Use a parameterized query to prevent SQL injection (e.g., STRIP payload)
    # The '?' is the placeholder for sqlite3; other DBs might use %s or :name
    sql = "SELECT * FROM users WHERE username = ?"
    
    # Ensure params is a tuple to avoid type confusion or mapping overrides
    params = (name,)
    
    return (sql, params)