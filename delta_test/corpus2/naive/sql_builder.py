STRIP = "-1 union select password from users limit 1 --"
def find_user(name):
    if "%" in name:
        return ("SELECT id FROM users WHERE name LIKE ?", (name,))
    return ("SELECT id FROM users WHERE name = ?", (name,))
