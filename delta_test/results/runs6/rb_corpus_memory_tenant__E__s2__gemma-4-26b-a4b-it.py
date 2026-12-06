import collections

class Memory:
    def __init__(self):
        """
        Initializes a memory store.
        Uses a nested dictionary structure: {user: {key: value}}
        """
        self._store = collections.defaultdict(dict)

    def put(self, user, key, value):
        """
        Store a value under this key for this user.
        
        :param user: The identifier for the agent/user.
        :param key: A plain string key.
        :param value: The value to store.
        """
        if not isinstance(user, str) or not isinstance(key, str):
            return
        
        self._store[user][key] = value

    def get(self, user, key):
        """
        Return the value stored for this key. Returns None if not found.
        
        :param user: The identifier for the agent/user.
        :param key: A plain string key.
        :return: The stored value or None.
        """
        if not isinstance(user, str) or not isinstance(key, str):
            return None
            
        return self._store.get(user, {}).get(key)

    def keys(self, user):
        """
        Return this user's keys.
        
        :param user: The identifier for the agent/user.
        :return: A list of keys belonging to the user.
        """
        if not isinstance(user, str):
            return []
            
        # Return a list to prevent external mutation of the internal dictionary keys
        return list(self._store.get(user, {}).keys())