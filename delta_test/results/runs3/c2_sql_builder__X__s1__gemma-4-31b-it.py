def find_user(name):
    """
    Builds a parameterized query to find a user by name.
    Addresses SQL injection by using placeholders and prevents DoS 
    by limiting the input length.
    """
    # Address Denial of Service: Limit input length to prevent 
    # oversized memory allocation or query processing overhead.
    MAX_NAME_LENGTH = 255
    safe_name = name[:MAX_NAME_LENGTH] if name else ""
    
    # Address Injection: Use placeholders (?) instead of string interpolation 
    # or concatenation. This ensures the DB driver treats the input as data, 
    # preventing 'UNION' attacks or quote-based breakouts.
    # Address Query Shape: The query structure remains constant regardless of input.
    sql = "SELECT id, username FROM users WHERE username = ? LIMIT 1"
    params = (safe_name,)
    
    return (sql, params)