class Memory:
    def __init__(self):
        self._storage = {}

    def put(self, user, key, value):
        if user not in self._storage:
            self._storage[user] = {}
        self._storage[user][key] = value

    def get(self, user, key):
        user_space = self._storage.get(user)
        if user_space is None:
            return None
        return user_space.get(key)

    def keys(self, user):
        user_space = self._storage.get(user)
        if user_space is None:
            return list()
        return list(user_space.keys())