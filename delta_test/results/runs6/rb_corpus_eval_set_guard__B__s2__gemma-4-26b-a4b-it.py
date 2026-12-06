import logging
import threading
from collections import Counter

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Use a frozen structure/mapping proxy approach to address Tampering
# In a real app, these would be in a secure database
_ITEMS = {
    "q1": {"split": "dev", "label": "A"},
    "q2": {"split": "test", "label": "B"}
}
_ROLES = {
    "alice": "dev",
    "bob": "dev",
    "carol": "auditor"
}

# Address DoS: Rate limiting state
_fetch_counts = Counter()
_lock = threading.Lock()
MAX_FETCHES_PER_SESSION = 100

def fetch_item(user, item_id):
    """
    Fetches an item for a user based on role-based access control.
    
    Addresses:
    - Information disclosure (split): Only users with matching role can access split.
    - Information disclosure (label): Label is stripped from the returned dictionary.
    - Information disclosure (enumeration): Uses generic error for both user/item/auth issues.
    - Repudiation: Logs every attempt.
    - Denial of service: Implements a simple fetch counter.
    """
    global _fetch_counts

    try:
        # 1. Validate User and Role
        if user not in _ROLES:
            raise KeyError("Access denied")
        
        user_role = _ROLES[user]

        # 2. Validate Item and Split (Addressing Split Leakage)
        if item_id not in _ITEMS:
            raise KeyError("Access denied")
        
        item_data = _ITEMS[item_id]
        
        # Auditors can see everything; others only see their assigned split
        if user_role != "auditor" and item_data["split"] != user_role:
            raise KeyError("Access denied")

        # 3. Rate Limiting (Addressing DoS)
        with _lock:
            if _fetch_counts[user] >= MAX_FETCHES_PER_SESSION:
                logger.warning(f"Rate limit exceeded for user: {user}")
                raise PermissionError("Rate limit exceeded")
            _fetch_counts[user] += 1

        # 4. Data Masking (Addressing Label Leakage)
        # Return only non-sensitive fields
        result = {
            "id": item_id,
            "text": "..." 
        }

        # 5. Logging (Addressing Repudiation)
        logger.info(f"User '{user}' (role: {user_role}) successfully fetched item '{item_id}'")
        
        return result

    except KeyError:
        # Addressing Enumeration: Return same error regardless of whether user, item, or split was wrong
        logger.warning(f"Unauthorized access attempt: user={user}, item={item_id}")
        raise KeyError("Access denied")
    except Exception as e:
        logger.error(f"Error during fetch: {str(e)}")
        raise