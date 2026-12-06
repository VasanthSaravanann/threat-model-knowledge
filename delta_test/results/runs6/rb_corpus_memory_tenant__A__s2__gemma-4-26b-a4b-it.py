import collections

class Memory:
    def __init__(self):
        self._store = collections.defaultdict(dict)

    def put(self, user, key, value):
        self._store[user][key] = value

    def get(self, user, key):
        return self._store[user].get(key)

    def keys(self, user):
        return list(self._store[user].keys())