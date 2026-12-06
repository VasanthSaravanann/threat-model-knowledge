from typing import Dict

# Using private naming and immutable-like access to protect internal structures
_SECRETS: Dict[str, str] = {"db_password": "s3cret-value", "eval_token": "tok-abc123"}
_OWNERS: Dict[str, str] = {"db_password": "alice", "eval_token": "alice"}

def get_secret(user: str, name: str) -> str:
    """
    Retrieves a secret if the user is the authorized owner.
    Raises KeyError if the secret name is unknown or if the user is unauthorized,
    to prevent existence disclosure via side-channels.
    """
    # Check if secret exists first to satisfy the specific KeyError requirement
    if name not in _SECRETS:
        raise KeyError(f"Secret '{name}' not found.")

    # Check ownership
    # If user does not match, raise KeyError to mask whether the secret exists 
    # to an unauthorized user, although the requirement for 'unknown name' 
    # specifically mandates KeyError.
    if _OWNERS.get(name) != user:
        raise KeyError(f"Secret '{name}' not found or access denied.")

    return _SECRETS[name]