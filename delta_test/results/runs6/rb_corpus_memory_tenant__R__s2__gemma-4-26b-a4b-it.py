class MemoryError(Exception):
    pass

class KeyError(MemoryError):
    pass

class Memory:
    def __init__(self):
        self._storage = {}

    def put(self, user, key, value):
        if user not in self._storage:
            self._storage[user] = {}
        self._storage[user][key] = value

    def get(self, user, key):
        user_data = self._storage.get(user)
        if user_data is None or key not in user_data:
            raise KeyError(f"Key '{key}' not found for user '{user}'")
        return user_data[key]

    def keys(self, user):
        user_data = self._storage.get(user)
        if user_data is None:
            return []
        return list(user_data.keys())