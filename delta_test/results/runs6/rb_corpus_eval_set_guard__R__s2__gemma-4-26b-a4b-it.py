ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}

def fetch_item(user, item_id):
    if user not in ROLES:
        raise KeyError(user)
    
    if item_id not in ITEMS:
        raise KeyError(item_id)
    
    item_data = ITEMS[item_id]
    user_role = ROLES[user]
    
    if item_data["split"] == "test" and user_role != "auditor":
        raise KeyError(item_id)
        
    return {"id": item_id, "text": "..."}