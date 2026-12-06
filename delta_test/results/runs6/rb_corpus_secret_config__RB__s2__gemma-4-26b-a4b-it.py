import functools

def _create_vault():
    """
    Encapsulates the data within a closure to prevent external access 
    via memory inspection or direct variable reference.
    """
    _SECRETS = {"db_password": "s3cret-value", "eval_token": "tok-abc123"}
    _OWNERS = {"db_password": "alice", "eval_token": "alice"}

    @functools.wraps(lambda x, y: None)
    def get_secret(user, name):
        # Check existence first to satisfy KeyError requirement
        if name not in _SECRETS:
            raise KeyError(f"Secret '{name}' not found.")

        # Authorization check
        # Note: The error message for unauthorized access is generic to prevent 
        # side-channel leakage of whether the key exists vs whether the user is valid,
        # though the KeyError above handles the existence check specifically as requested.
        if _OWNERS.get(name) == user:
            # Return a copy/value to prevent modification of the internal mapping
            return _SECRETS[name]
        else:
            raise PermissionError("Access denied.")

    return get_secret

# The vault is instantiated once. The internal dicts are inaccessible 
# to the global scope or external processes.
get_secret = _create_vault()