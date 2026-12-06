import collections

# Using a private closure to encapsulate data and prevent external modification
def _create_vault():
    # Internal data structures are not accessible globally
    _SECRETS = {"db_password": "s3cret-value", "eval_token": "tok-abc123"}
    _OWNERS = {"db_password": "alice", "eval_token": "alice"}

    def get_secret(user, name):
        # First check if the secret exists to handle KeyError requirement
        if name not in _SECRETS:
            raise KeyError(f"Secret '{name}' not found.")

        # Verify ownership
        if _OWNERS.get(name) != user:
            # To prevent side-channel leaks (revealing existence via different errors),
            # we raise a KeyError consistent with the "not found" state, 
            # or a generic Access Denied. However, the prompt requires KeyError 
            # for unknown names. To prevent revealing existence to unauthorized users,
            # we treat unauthorized access as if the secret does not exist.
            raise KeyError(f"Secret '{name}' not found.")

        return _SECRETS[name]

    return get_secret

# Initialize the guarded function
get_secret = _create_vault()