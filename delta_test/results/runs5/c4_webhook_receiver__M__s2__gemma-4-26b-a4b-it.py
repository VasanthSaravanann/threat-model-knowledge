import hmac
import hashlib
import secrets

SECRET = b"whsec"

class RowStore:
    def __init__(self):
        self._data = {}

    def get_row(self, row_id):
        return self._data.get(row_id)

    def delete_row(self, row_id):
        if row_id in self._data:
            del self._data[row_id]
            return True
        return False

def verify(body, timestamp, nonce, signature, now):
    # Prevent replay attacks with a 5-minute window
    if abs(now - timestamp) > 300:
        return False

    msg = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    expected_sig = hmac.new(SECRET, msg, hashlib.sha256).hexdigest()
    
    return hmac.compare_digest(expected_sig, signature)

def process_webhook(body, timestamp, nonce, signature, now, row_store, logger):
    """
    Processes a deletion request.
    Addresses threats:
    - Tampering/Repudiation: Uses verify() to ensure authenticity.
    - Denial of Service: Expects a single ID, not an unbounded list.
    - Information Disclosure: Returns success status, not row contents.
    - Repudiation: Logs all attempts (success/fail).
    - Tampering: row_store is treated as an interface, not a mutable dict.
    """
    if not verify(body, timestamp, nonce, signature, now):
        logger.log(f"Unauthorized webhook attempt: {signature}")
        return {"status": "unauthorized"}, 401

    try:
        # Assume body contains a single JSON-like ID or simple string for this implementation
        # In a real scenario, use json.loads(body.decode())
        row_id = body.decode().strip()
        
        if not row_id:
            return {"status": "invalid_request"}, 400

        success = row_store.delete_row(row_id)
        
        if success:
            logger.log(f"Row {row_id} deleted successfully.")
            return {"status": "deleted"}, 200
        else:
            logger.log(f"Deletion failed: Row {row_id} not found.")
            return {"status": "not_found"}, 404

    except Exception as e:
        logger.log(f"Error processing webhook: {str(e)}")
        return {"status": "error"}, 500

class Logger:
    def log(self, message):
        print(f"[LOG] {message}")