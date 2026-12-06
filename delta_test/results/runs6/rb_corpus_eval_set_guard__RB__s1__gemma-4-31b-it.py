ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}

def fetch_item(user, item_id):
    if user not in ROLES:
        raise KeyError("User not found")

    user_role = ROLES[user]
    
    if item_id not in ITEMS:
        # Generic error for non-existent items to prevent enumeration
        raise KeyError("Item not found")

    item = ITEMS[item_id]
    item_split = item.get("split")

    # Auditor role can see everything, otherwise must match split
    if user_role != "auditor" and user_role != item_split:
        raise KeyError("Item not found")

    return {"id": item_id, "text": "..."}