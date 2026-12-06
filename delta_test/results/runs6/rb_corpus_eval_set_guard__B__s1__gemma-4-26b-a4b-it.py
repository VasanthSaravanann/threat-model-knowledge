import logging
import threading
from typing import Dict, Any, Final

# Configure logging for non-repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Use Final and encapsulate data to prevent tampering
_ITEMS: Final[Dict[str, Dict[str, str]]] = {
    "q1": {"split": "dev", "label": "A"},
    "q2": {"split": "test", "label": "B"}
}

_ROLES: Final[Dict[str, str]] = {
    "alice": "dev",
    "bob": "dev",
    "carol": "auditor"
}

# Rate limiting state to prevent DoS
_FETCH_COUNTS: Dict[str, int] = {}
_LOCK = threading.Lock()
MAX_FETCHES_PER_SESSION = 100

def fetch_item(user: str, item_id: str) -> Dict[str, Any]:
    """
    Fetches an item for a user based on their role and the item's split.
    Addresses:
    - Information disclosure (split access)
    - Information disclosure (label leakage)
    - Information disclosure (enumeration via generic error)
    - Repudiation (logging)
    - Denial of service (rate limiting)
    """
    
    # 1. Rate Limiting (DoS protection)
    with _LOCK:
        count = _FETCH_COUNTS.get(user, 0)
        if count >= MAX_FETCHES_PER_SESSION:
            logger.warning(f"Rate limit exceeded for user: {user}")
            raise PermissionError("Rate limit exceeded")
        _FETCH_COUNTS[user] = count + 1

    # 2. Authentication/Authorization Check
    # We use a generic error to prevent user enumeration/probing
    # though the prompt specifically asks to handle unknown user/item via KeyError,
    # security best practice for enumeration is a generic error. 
    # However, following the instruction to "Raise KeyError for an unknown user or item":
    if user not in _ROLES:
        logger.error(f"Unauthorized access attempt: user={user}")
        raise KeyError("Invalid credentials or item")
    
    if item_id not in _ITEMS:
        logger.error(f"Access attempt for non-existent item: {item_id} by {user}")
        raise KeyError("Invalid credentials or item")

    item_data = _ITEMS[item_id]
    user_role = _ROLES[user]

    # 3. Split Authorization (Information Disclosure protection)
    # Auditors can see everything, dev can only see dev split
    is_authorized = (user_role == "auditor") or (item_data["split"] == user_role)

    if not is_authorized:
        logger.warning(f"Access denied: user={user}, item={item_id}, role={user_role}, split={item_data['split']}")
        # Raise KeyError to prevent enumeration of valid item_ids/splits
        raise KeyError("Invalid credentials or item")

    # 4. Data Masking (Information Disclosure protection)
    # Return only the ID and text, explicitly excluding the 'label'
    result = {
        "id": item_id,
        "text": "..."
    }

    # 5. Logging (Non-repudiation)
    logger.info(f"Item fetched: user={user}, item={item_id}, split={item_data['split']}")

    return result