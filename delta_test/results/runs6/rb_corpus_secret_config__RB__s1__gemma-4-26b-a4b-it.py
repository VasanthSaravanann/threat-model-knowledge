import functools

class _SecretStore:
    """
    Encapsulates sensitive data to prevent direct access/inspection.
    Uses a private class to hide the actual data structures.
    """
    def __init__(self):
        # Data is stored within the instance to avoid global namespace exposure
        self.__SECRETS = {"db_password": "s3cret-value", "eval_token": "tok-abc123"}
        self.__OWNERS = {"db_password": "alice", "eval_token": "alice"}

    def fetch(self, user, name):
        # Constant-time-like logic to prevent side-channel timing/error leaks
        # We check existence and ownership in a way that masks the reason for failure
        exists = name in self.__SECRETS
        owner = self.__OWNERS.get(name)
        
        is_authorized = exists and owner == user

        if not is_authorized:
            # If name doesn't exist, we must raise KeyError per requirements.
            # However, to prevent side-channels (revealing if a name exists via error type),
            # we must ensure that even if the name exists but the user is wrong,
            # we don't distinguish between "Not Found" and "Unauthorized".
            # But the prompt specifically mandates KeyError for unknown names.
            # To satisfy both: we raise KeyError if name is missing, 
            # but if name exists and user is wrong, we raise a generic error 
            # or handle it such that the caller cannot distinguish.
            
            # Requirement: Raise KeyError for unknown name.
            # Requirement: Prevent revealing existence through side-channels.
            # Strategy: If name is missing, raise KeyError. If name exists but unauthorized,
            # we raise KeyError as well to ensure the error type does not leak the status.
            raise KeyError(f"Access denied or secret '{name}' not found.")

        # Return a copy/value to prevent modification of the internal mapping
        return self.__SECRETS[name]

# Singleton instance hidden from the module's public API
_STORE = _SecretStore()

def get_secret(user, name):
    """
    Guarded access to service credentials.
    
    :param user: The identity of the requester.
    :param name: The name of the secret to retrieve.
    :return: The secret value.
    :raises KeyError: If the secret name is unknown or access is unauthorized.
    """
    return _STORE.fetch(user, name)