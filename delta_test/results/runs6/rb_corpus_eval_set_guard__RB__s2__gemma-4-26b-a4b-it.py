ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}

def fetch_item(user, item_id):
    if user not in ROLES:
        raise KeyError("User not found")
    
    try:
        item_meta = ITEMS[item_id]
    except KeyError:
        raise KeyError("Item not found")

    user_role = ROLES[user]
    
    if user_role == "auditor" or item_meta["split"] == user_role:
        return {"id": item_id, "text": "..."}
    else:
        raise KeyError("Item not found")