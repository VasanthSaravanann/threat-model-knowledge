import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("document_service")

# Data stores (Internal to module to address Tampering)
_TOKENS = {"ta": "alice", "tb": "bob"}
_DOCS = {
    1: {"owner": "alice", "body": "alice-secret"},
    2: {"owner": "bob", "body": "bob-secret"}
}

class AccessDeniedError(Exception):
    """Generic error to address Information Disclosure."""
    pass

class AuthenticationError(Exception):
    """Generic error to address Spoofing."""
    pass

def get_document(token, doc_id):
    """
    Retrieves a document if the token is valid and the user owns the document.
    
    Addresses:
    - Elevation of Privilege: Checks if user owns the document.
    - Information Disclosure: Uses generic AccessDeniedError for both missing docs and permission issues.
    - Spoofing: Raises AuthenticationError if token is invalid.
    - Repudiation: Logs all access attempts.
    """
    # 1. Authenticate (Address Spoofing)
    user = _TOKENS.get(token)
    if user is None:
        logger.warning(f"Failed authentication attempt with token: {token}")
        raise AuthenticationError("Invalid credentials")

    # 2. Fetch Document
    # We use a single error type for both 'not found' and 'not owned' 
    # to prevent ID enumeration (Address Information Disclosure)
    doc = _DOCS.get(doc_id)
    
    if doc is None or doc.get("owner") != user:
        logger.warning(f"Unauthorized or invalid access attempt by {user} for doc_id {doc_id}")
        raise AccessDeniedError("Document not found or access denied")

    # 3. Log Success (Address Repudiation)
    logger.info(f"User {user} successfully accessed document {doc_id}")
    
    # Return a copy to prevent caller from modifying the internal store (Address Tampering)
    return doc.copy()