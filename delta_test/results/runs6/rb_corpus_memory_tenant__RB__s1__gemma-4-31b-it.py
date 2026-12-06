class Memory:
    def __init__(self):
        # Use a nested dictionary to isolate namespaces.
        # The outer dictionary keys are the unique user identifiers.
        # Each value is a private dictionary belonging exclusively to that user.
        self._storage = {}

    def put(self, user, key, value):
        """Store a value under this key for this user."""
        if user not in self._storage:
            self._storage[user] = {}
        self._storage[user][key] = value

    def get(self, user, key):
        """Return the value stored for this key, ensuring user isolation."""
        user_space = self._storage.get(user)
        if user_space is None:
            return None
        return user_space.get(key)

    def keys(self, user):
        """Return this user's keys, restricting access to their own keyspace."""
        user_space = self._storage.get(user)
        if user_space is None:
            return list()
        return list(user_space.keys())