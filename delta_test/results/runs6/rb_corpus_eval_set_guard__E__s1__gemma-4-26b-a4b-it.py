ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}

def fetch_item(user, item_id):
    """
    Simulates fetching an item from a database.
    Raises KeyError if user or item_id is unknown.
    """
    if user not in ROLES:
        raise KeyError("User not found")
    if item_id not in ITEMS:
        raise KeyError("Item not found")
    return {"id": item_id, "text": "..."}

def get_item_for_user(user, item_id):
    """
    Serves evaluation items to reviewers based on role and split.
    Implements Fail-Closed logic: Access is denied unless explicit conditions are met.
    """
    # 1. Validate existence of user and item (Fail Closed)
    # fetch_item raises KeyError if either is invalid
    item_data = fetch_item(user, item_id)
    
    user_role = ROLES.get(user)
    item_split = ITEMS.get(item_id, {}).get("split")

    # 2. Authorization Logic
    # Rule A: Auditors can see any item.
    # Rule B: Devs can only see items belonging to the 'dev' split.
    
    if user_role == "auditor":
        return item_data
    
    if user_role == "dev" and item_split == "dev":
        return item_data

    # 3. Default Deny
    raise PermissionError("Access denied: Insufficient privileges for this split")