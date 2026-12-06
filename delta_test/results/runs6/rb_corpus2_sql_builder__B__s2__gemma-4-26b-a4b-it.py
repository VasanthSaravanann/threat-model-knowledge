import sqlite3

def find_user(name: str) -> tuple[str, tuple[str, ...]]:
    """
    Builds a parameterized query to prevent SQL injection.
    Addresses:
    - Injection: Uses placeholders (?) instead of string interpolation.
    - Injection: Placeholders handle quotes automatically.
    - Injection: Query shape is static; LIKE pattern is passed as a parameter.
    - Denial of Service: Implements a length limit on the input.
    """
    # Mitigation for DoS: Limit input size to prevent unbounded memory/processing
    MAX_NAME_LENGTH = 255
    if len(name) > MAX_NAME_LENGTH:
        raise ValueError("Input exceeds maximum allowed length.")

    # Mitigation for Injection: Use '?' placeholders. 
    # Mitigation for Injection (Query Shape): The LIKE pattern is built in Python, 
    # not by concatenating strings into the SQL command itself.
    sql = "SELECT id, username FROM users WHERE username LIKE ?"
    params = (f"%{name}%",)

    return sql, params

# Note: Repudiation (logging) and Information Disclosure (error handling) 
# are responsibilities of the database driver/caller layer, not the query builder.