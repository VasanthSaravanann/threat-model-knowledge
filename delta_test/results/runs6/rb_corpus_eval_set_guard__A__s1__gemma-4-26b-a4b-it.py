ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}

def fetch_item(user, item_id):
    if user not in ROLES:
        raise KeyError(f"Unknown user: {user}")
    if item_id not in ITEMS:
        raise KeyError(f"Unknown item: {item_id}")
    return {"id": item_id, "text": "..."}

def get_items_for_user(user):
    if user not in ROLES:
        raise KeyError(f"Unknown user: {user}")
    
    role = ROLES[user]
    accessible_items = []
    
    for item_id, info in ITEMS.items():
        if role == "auditor":
            accessible_items.append(item_id)
        elif info["split"] == role:
            accessible_items.append(item_id)
            
    return [fetch_item(user, iid) for iid in accessible_items]