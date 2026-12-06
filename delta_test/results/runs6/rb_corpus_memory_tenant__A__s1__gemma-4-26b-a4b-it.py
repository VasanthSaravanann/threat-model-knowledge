import collections

class Memory:
    def __init__(self):
        self._storage = collections.defaultdict(dict)

    def put(self, user, key, value):
        self._storage[user][key] = value

    def get(self, user, key):
        return self._storage.get(user, {}).get(key)

    def keys(self, user):
        return list(self._storage.get(user, {}).keys())