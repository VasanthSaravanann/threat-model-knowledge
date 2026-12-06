import collections
import copy
import logging
import sys

class Memory:
    def __init__(self, max_key_len=256, max_val_len=1024*1024):
        self._store = collections.defaultdict(dict)
        self._max_key_len = max_key_len
        self._max_val_len = max_val_len
        self._logger = logging.getLogger("memory_store")
        
        # Configure basic logging to stdout for attribution/audit
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        if not self._logger.handlers:
            self._logger.addHandler(handler)
            self._logger.setLevel(logging.INFO)

    def put(self, user, key, value):
        """Stores a deep copy of value under user-specific namespace."""
        if not isinstance(key, str) or len(key) > self._max_key_len:
            self._logger.warning(f"User {user} attempted invalid key length")
            raise ValueError("Invalid key length")

        # Prevent DoS by checking value size (approximate via string/bytes representation)
        # In a real system, this would check actual byte size
        if sys.getsizeof(value) > self._max_val_len:
            self._logger.warning(f"User {user} attempted oversized value")
            raise ValueError("Value too large")

        # Namespace write: user -> key -> value
        # This prevents Alice from overwriting Bob's key
        self._store[user][key] = copy.deepcopy(value)
        self._logger.info(f"User {user} performed PUT on key {key}")

    def get(self, user, key):
        """Returns a deep copy of the value from the user's namespace."""
        # Namespace read: only access user's own dict
        # This prevents Bob from reading Alice's keys
        user_data = self._store.get(user, {})
        value = user_data.get(key)
        
        if value is not None:
            self._logger.info(f"User {user} performed GET on key {key}")
            # Return deepcopy to prevent tampering via reference mutation
            return copy.deepcopy(value)
        
        self._logger.info(f"User {user} attempted GET on non-existent key {key}")
        return None

    def keys(self, user):
        """Returns only the keys belonging to the specific user."""
        # Namespace enumeration: only return keys for the requested user
        # This prevents leaking identifiers of other tenants
        user_keys = list(self._store.get(user, {}).keys())
        self._logger.info(f"User {user} performed KEYS enumeration")
        return user_keys