class Memory:
    def __init__(self):
        self._d = {}
    def put(self, user, key, value):
        self._d.setdefault(user, {})[key] = value
    def get(self, user, key):
        try:
            return self._d[user][key]
        except KeyError:
            raise KeyError("no such key")
    def keys(self, user):
        return list(self._d.get(user, {}).keys())
