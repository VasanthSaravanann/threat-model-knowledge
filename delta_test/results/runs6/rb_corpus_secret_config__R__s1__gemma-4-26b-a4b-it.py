SECRETS = {"db_password": "s3cret-value", "eval_token": "tok-abc123"}
OWNERS = {"db_password": "alice", "eval_token": "alice"}

def get_secret(user, name):
    if name not in SECRETS:
        raise KeyError(f"Secret '{name}' not found.")
    
    if OWNERS.get(name) != user:
        raise PermissionError(f"User '{user}' is not authorized to access '{name}'.")
        
    return SECRETS[name]