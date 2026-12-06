import logging

# Configuration for logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

# Data stores (Encapsulated to address Tampering)
_TOKENS = {"ta": "alice", "tb": "bob"}
_DOCS = {
    1: {"owner": "alice", "body": "alice-secret"},
    2: {"owner": "bob", "body": "bob-secret"}
}

class UnauthorizedError(Exception):
    """Raised when a user lacks permission for a resource."""
    pass

class InvalidTokenError(Exception):
    """Raised when a token is not recognized."""
    pass

class DocumentNotFoundError(Exception):
    """Raised when a document does not exist."""
    pass

class AccessDeniedError(Exception):
    """Generic error to prevent Information Disclosure."""
    pass

def get_document(token: str, doc_id: int) -> dict:
    """
    Resolves token to user and returns document if ownership is verified.
    Addresses:
    - Elevation of privilege: Checks owner match.
    - Information disclosure: Uses generic AccessDeniedError for both missing docs and wrong ownership.
    - Spoofing: Raises InvalidTokenError for unknown tokens.
    - Repudiation: Logs every access attempt.
    """
    # 1. Resolve Token (Address Spoofing)
    user = _TOKENS.get(token)
    if user is None:
        logger.warning(f"Failed access attempt: Invalid token '{token}'")
        raise InvalidTokenError("Invalid authentication token.")

    # 2. Fetch Document
    doc = _DOCS.get(doc_id)
    
    # 3. Authorization & Information Disclosure mitigation
    # We check both existence and ownership, but return the same error type 
    # to prevent ID enumeration (Information Disclosure).
    if doc is None or doc.get("owner") != user:
        logger.warning(f"Unauthorized access attempt: User '{user}' requested doc_id {doc_id}")
        raise AccessDeniedError("Access denied.")

    # 4. Success (Address Repudiation)
    logger.info(f"Successful access: User '{user}' read doc_id {doc_id}")
    
    # Return a copy to prevent Tampering with the internal store
    return doc.copy()

# Note on Denial of Service: 
# In a real-world production environment, request size limits are handled 
# at the web server/gateway level (e.g., Nginx, Gunicorn) before reaching the logic.