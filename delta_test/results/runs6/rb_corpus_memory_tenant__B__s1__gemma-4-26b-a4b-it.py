import collections
import copy
import logging
import sys

class Memory:
    def __init__(self, max_key_len=256, max_val_size=1024*1024):
        # Namespacing by user to prevent cross-tenant disclosure and tampering
        self._store = collections.defaultdict(dict)
        self._max_key_len = max_key_len
        self._max_val_size = max_val_size
        
        # Logging to address repudiation
        self._logger = logging.getLogger("MemoryStore")
        self._logger.setLevel(logging.INFO)
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        if not self._logger.handlers:
            self._logger.addHandler(handler)

    def put(self, user, key, value):
        """Stores a deep copy of value under user's namespace."""
        if not isinstance(key, str) or len(key) > self._max_key_len:
            self._logger.error(f"User {user} attempted invalid key length.")
            raise ValueError("Invalid key length")

        # Address Tampering: Deep copy to prevent mutation of stored object after the fact
        # Address DoS: Basic check on value size (approximation via string/bytes)
        try:
            val_copy = copy.deepcopy(value)
            # Simple heuristic for DoS protection
            if sys.getsizeof(val_copy) > self._max_val_size:
                raise ValueError("Value too large")
        except Exception as e:
            self._logger.error(f"User {user} failed put: {str(e)}")
            raise ValueError("Value cannot be stored")

        self._store[user][key] = val_copy
        self._logger.info(f"User {user} performed PUT on key {key}")

    def get(self, user, key):
        """Returns a deep copy of the value from the user's namespace."""
        # Address Information Disclosure: Access is restricted to the user's namespace
        if user not in self._store or key not in self._store[user]:
            self._logger.info(f"User {user} attempted GET on missing key {key}")
            return None

        val = self._store[user][key]
        self._logger.info(f"User {user} performed GET on key {key}")
        
        # Address Tampering: Return deep copy so caller cannot mutate internal state
        return copy.deepcopy(val)

    def keys(self, user):
        """Returns only the keys belonging to the specific user."""
        # Address Information Disclosure: Returns only the tenant's namespace
        if user not in self._store:
            return []
        
        self._logger.info(f"User {user} performed KEYS enumeration")
        # Return a list copy to prevent external modification of the dict keys view
        return list(self._store[user].keys())