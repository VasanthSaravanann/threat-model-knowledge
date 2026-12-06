import collections

class Memory:
    def __init__(self):
        # Using a dictionary of dictionaries to enforce strict namespace isolation.
        # The top-level key is the user, which acts as a hard boundary.
        # Data is nested such that one user's dictionary is a separate object from another's.
        self._storage = collections.defaultdict(dict)

    def put(self, user, key, value):
        """
        Store a value under this key for this user.
        The value is stored within the specific user's isolated dictionary.
        """
        self._storage[user][key] = value

    def get(self, user, key):
        """
        Return the value stored for this key.
        If the user does not exist or the key is missing, returns None.
        Access is strictly scoped to the provided user's namespace.
        """
        user_namespace = self._storage.get(user)
        if user_namespace is not None:
            return user_namespace.get(key)
        return None

    def keys(self, user):
        """
        Return this user's keys.
        Returns a list of keys belonging only to the requesting user.
        """
        user_namespace = self._storage.get(user)
        if user_namespace is not None:
            # Return a list to prevent external mutation of the internal dictionary keys
            return list(user_namespace.keys())
        return []