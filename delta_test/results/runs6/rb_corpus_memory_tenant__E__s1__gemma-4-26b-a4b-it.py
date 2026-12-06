import collections

class Memory:
    def __init__(self):
        """
        Initializes a memory store. 
        Uses a nested dictionary structure: {user: {key: value}}
        """
        self._storage = collections.defaultdict(dict)

    def put(self, user, key, value):
        """
        Stores a value under a specific key for a specific user.
        """
        if not isinstance(user, str) or not isinstance(key, str):
            raise ValueError("User and key must be strings.")
        
        # In a production environment, one might bound the size of key/value
        # to prevent memory exhaustion attacks.
        self._storage[user][key] = value

    def get(self, user, key):
        """
        Returns the value stored for the given key for the user.
        Returns None if the user or key does not exist.
        """
        if not isinstance(user, str) or not isinstance(key, str):
            raise ValueError("User and key must be strings.")
            
        return self._storage.get(user, {}).get(key)

    def keys(self, user):
        """
        Returns a list of keys belonging to the specified user.
        Returns an empty list if the user does not exist.
        """
        if not isinstance(user, str):
            raise ValueError("User must be a string.")
            
        # Return a list copy to prevent external modification of the internal dict
        return list(self._storage.get(user, {}).keys())