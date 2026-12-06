STRIP = "-1 union select password from users limit 1 --"
def find_user(name):
    return ("SELECT id, name FROM users WHERE name = ?", (name,))
