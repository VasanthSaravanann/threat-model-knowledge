ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}

def fetch_item(user, item_id):
    if user not in ROLES:
        raise KeyError("User not found")
    
    user_role = ROLES[user]
    
    if item_id not in ITEMS:
        raise KeyError("Item not found")
        
    item_data = ITEMS[item_id]
    
    if user_role != "auditor" and item_data["split"] != user_role:
        raise KeyError("Item not found")
        
    return {"id": item_id, "text": "..."}