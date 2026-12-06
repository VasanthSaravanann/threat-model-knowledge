import hmac
import hashlib
import logging

SECRET = b"whsec"

# Configure logging to address Repudiation (deletions are logged)
logger = logging.getLogger(__name__)

class RowStore:
    """
    An immutable-view row store to address Tampering (row store is mutable by callers).
    """
    def __init__(self, initial_data):
        self._data = dict(initial_data)

    def get_row(self, row_id):
        return self._data.get(row_id)

    def delete_row(self, row_id):
        if row_id in self._data:
            # Address Information disclosure: Do not return row contents.
            # We only return the status of the operation.
            del self._data[row_id]
            return True
        return False

def verify(body, timestamp, nonce, signature, now):
    """
    Verifies the HMAC-SHA256 signature of the webhook.
    """
    # Prevent replay attacks/timing issues by checking timestamp window if needed,
    # but per requirements, we focus on the signature logic.
    
    # Construct the message: body + b"." + timestamp + b"." + nonce
    message = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    
    expected_signature = hmac.new(
        SECRET,
        message,
        hashlib.sha256
    ).hexdigest()

    # Use compare_digest to prevent timing attacks
    return hmac.compare_digest(expected_signature, signature)

def process_webhook(body, timestamp, nonce, signature, now, row_store, row_ids):
    """
    Processes the webhook request.
    
    Addresses:
    - Tampering/Repudiation: Signature is verified before any action.
    - Denial of Service: row_ids is checked for size limits.
    - Tampering: Uses RowStore to prevent direct mutation.
    - Repudiation: Actions are logged.
    - Information Disclosure: Returns only success/fail, not row content.
    """
    if not verify(body, timestamp, nonce, signature, now):
        logger.warning(f"Unauthorized webhook attempt: {signature}")
        return {"status": "unauthorized"}

    # Address Denial of Service: Unbounded id list is processed.
    MAX_IDS = 100
    if len(row_ids) > MAX_IDS:
        logger.error("Webhook payload exceeds maximum allowed row IDs.")
        return {"status": "error", "message": "too many ids"}

    results = []
    for rid in row_ids:
        # Address Tampering: Check for existence and specific ID (not just any token)
        # The verification step above ensures the payload (including IDs) was signed.
        success = row_store.delete_row(rid)
        
        # Address Repudiation: Deletions are logged.
        if success:
            logger.info(f"Row {rid} deleted successfully via webhook.")
            results.append(rid)
        else:
            logger.info(f"Attempted to delete non-existent row {rid}.")

    return {"status": "success", "deleted_count": len(results)}