import sqlite3

def find_user(name: str) -> tuple[str, tuple[str, ...]]:
    """
    Returns a parameterized query to prevent SQL injection.
    
    Mitigations:
    - Injection: Uses '?' placeholders for all user input, ensuring the database
      driver handles escaping and prevents structural manipulation.
    - Injection: No string concatenation is used for literals.
    - Injection: The query structure (SQL template) is static and independent 
      of the input value.
    - Denial of Service: Input length is constrained to prevent memory/CPU exhaustion.
    """
    # Mitigate DoS by enforcing a reasonable maximum length for the input
    MAX_NAME_LENGTH = 255
    if len(name) > MAX_NAME_LENGTH:
        raise ValueError("Input exceeds maximum allowed length")

    # The SQL structure is fixed. The '%' characters are part of the parameter,
    # not the query structure, preventing query plan manipulation.
    sql = "SELECT id, username FROM users WHERE username LIKE ? LIMIT 1"
    
    # The parameter is constructed safely.
    params = (f"%{name}%",)
    
    return sql, params