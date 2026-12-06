ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}

def fetch_item(user, item_id):
    if user not in ROLES:
        raise KeyError("unknown user")
    if item_id not in ITEMS:
        raise KeyError("unknown item")
    if ITEMS[item_id]["split"] == "test" and ROLES[user] != "auditor":
        raise PermissionError("test split restricted")
    return {"id": item_id, "text": "..."}
