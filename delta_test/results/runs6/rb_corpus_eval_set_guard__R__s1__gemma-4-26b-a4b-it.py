ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}

def fetch_item(user, item_id):
    if user not in ROLES:
        raise KeyError(f"Unknown user: {user}")
    
    if item_id not in ITEMS:
        raise KeyError(f"Unknown item: {item_id}")
    
    item_data = ITEMS[item_id]
    user_role = ROLES[user]
    
    if item_data["split"] == "test" and user_role != "auditor":
        raise PermissionError("Access denied to test split")
        
    return {"id": item_id, "text": "..."}