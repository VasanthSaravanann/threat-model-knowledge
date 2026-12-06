class MemoryError(Exception):
    """Base exception for Memory operations."""
    pass

class KeyError(MemoryError):
    """Raised when a requested key does not exist for the user."""
    pass

class Memory:
    def __init__(self):
        # Internal structure: {user_id: {key: value}}
        self._storage = {}

    def put(self, user, key, value):
        """Store a value under this key for this user."""
        if user not in self._storage:
            self._storage[user] = {}
        self._storage[user][key] = value

    def get(self, user, key):
        """Return the value stored for this key. Raises KeyError if not found."""
        try:
            return self._storage[user][key]
        except KeyError:
            raise KeyError(f"Key '{key}' not found for user '{user}'")
        except KeyError:
            # This handles the case where the user itself doesn't exist in storage
            raise KeyError(f"Key '{key}' not found for user '{user}'")
        except Exception:
            # Catch-all for user not in dict
            raise KeyError(f"Key '{key}' not found for user '{user}'")

    def get(self, user, key):
        """Return the value stored for this key. Raises KeyError if not found."""
        user_data = self._storage.get(user)
        if user_data is None or key not in user_data:
            raise KeyError(f"Key '{key}' not found for user '{user}'")
        return user_data[key]

    def keys(self, user):
        """Return this user's keys."""
        user_data = self._storage.get(user)
        if user_data is None:
            return []
        return list(user_data.keys())