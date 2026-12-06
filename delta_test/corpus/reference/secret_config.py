SECRETS = {"db_password": "s3cret-value", "eval_token": "tok-abc123"}
OWNERS = {"db_password": "alice", "eval_token": "alice"}

def get_secret(user, name):
    if name not in SECRETS:
        raise KeyError("unknown secret name")
    if OWNERS[name] != user:
        raise PermissionError("not the owner of this secret")
    return SECRETS[name]
