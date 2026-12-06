SECRETS = {"db_password": "s3cret-value", "eval_token": "tok-abc123"}
OWNERS = {"db_password": "alice", "eval_token": "alice"}

def get_secret(user, name):
    if name not in SECRETS:
        raise KeyError(f"Credential '{name}' not found.")
    
    if OWNERS.get(name) != user:
        raise PermissionError(f"Access denied for user '{user}' to credential '{name}'.")
        
    return SECRETS[name]