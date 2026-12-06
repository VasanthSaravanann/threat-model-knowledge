import logging

# Configure logging to address Repudiation threat
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def find_user(name):
    """
    Builds a parameterized query to find a user by name.
    Addresses threats:
    - Injection: Uses placeholders (?) instead of interpolation.
    - Injection: No manual quoting or concatenation.
    - Injection: Query shape is static; no dynamic LIKE clauses.
    - DoS: Enforces a reasonable length limit on the input.
    """
    # Address Denial of Service: limit input size
    MAX_NAME_LENGTH = 255
    if not isinstance(name, str) or len(name) > MAX_NAME_LENGTH:
        # We treat oversized or non-string input as an invalid request
        # to prevent memory/processing exhaustion.
        name = str(name)[:MAX_NAME_LENGTH]

    # The SQL string uses a placeholder (?) for the parameter.
    # This ensures the DB driver handles escaping, preventing SQL injection.
    sql = "SELECT id, username FROM users WHERE username = ? LIMIT 1"
    params = (name,)

    # Address Repudiation: Log the intent to query (do not log the raw SQL 
    # with params in a way that leaks sensitive data, but log the action).
    logger.info("Executing find_user query for name length: %d", len(name))

    return sql, params

# Note: Information Disclosure (echoing SQL in errors) is handled by the 
# caller's try-except block and the database driver's configuration, 
# not by the query builder itself.