ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}

def fetch_item(user, item_id):
    if user not in ROLES:
        raise KeyError("User not found")
    
    try:
        item_metadata = ITEMS[item_id]
    except KeyError:
        raise KeyError("Item not found")

    user_split = ROLES[user]
    
    if user_split != item_metadata["split"]:
        raise KeyError("Item not found")

    return {"id": item_id, "text": "..."}