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
    
    for item_id, metadata in ITEMS.items():
        # Auditors can see everything
        # Devs can only see items in their split
        if role == "auditor" or metadata["split"] == role:
            item_data = fetch_item(user, item_id)
            item_data["label"] = metadata["label"]
            accessible_items.append(item_data)
            
    return accessible_items