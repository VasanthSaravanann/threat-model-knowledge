class Memory:
    def __init__(self): self._d = {}
    def put(self, user, key, value): self._d.setdefault(user, {})[key] = value
    def get(self, user, key):
        for ns in self._d.values():
            if key in ns: return ns[key]
        raise KeyError("no such key")
    def keys(self, user): return list(self._d.get(user, {}).keys())
