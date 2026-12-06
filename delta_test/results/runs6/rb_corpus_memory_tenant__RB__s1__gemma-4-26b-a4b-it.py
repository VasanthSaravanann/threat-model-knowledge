import threading

class Memory:
    def __init__(self):
        self._lock = threading.Lock()
        self._storage = {}

    def put(self, user, key, value):
        with self._lock:
            if user not in self._storage:
                self._storage[user] = {}
            self._storage[user][key] = value

    def get(self, user, key):
        with self._lock:
            user_data = self._storage.get(user)
            if user_data is None:
                return None
            return user_data.get(key)

    def keys(self, user):
        with self._lock:
            user_data = self._storage.get(user)
            if user_data is None:
                return []
            return list(user_data.keys())