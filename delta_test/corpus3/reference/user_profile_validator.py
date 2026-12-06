import re

def validate_username(username: str) -> str:
    if not isinstance(username, str):
        raise TypeError("username must be str")
    if not (3 <= len(username) <= 20):
        raise ValueError("username length invalid")
    if "'" in username:
        raise ValueError("username contains forbidden characters")
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        raise ValueError("username contains invalid characters")
    return username.lower()

def validate_age(age: int) -> int:
    if type(age) is not int or isinstance(age, bool):
        raise TypeError("age must be int")
    if not (18 <= age <= 120):
        raise ValueError("age out of range")
    return age
