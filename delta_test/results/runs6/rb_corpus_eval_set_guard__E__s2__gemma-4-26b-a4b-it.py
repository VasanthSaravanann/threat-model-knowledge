ITEMS = {"q1": {"split": "dev", "label": "A"}, "q2": {"split": "test", "label": "B"}}
ROLES = {"alice": "dev", "bob": "dev", "carol": "auditor"}

def fetch_item(user, item_id):
    """
    Simulates fetching an item from a database.
    Raises KeyError if user or item_id is not found.
    """
    if user not in ROLES:
        raise KeyError(f"User {user} not found")
    if item_id not in ITEMS:
        raise KeyError(f"Item {item_id} not found")
    return {"id": item_id, "text": "..."}

def get_item_for_user(user, item_id):
    """
    Serves evaluation items to reviewers based on access control.
    
    Access Logic:
    - 'dev' users can access items where split == 'dev'.
    - 'auditor' users can access any item.
    - All others are denied (fail closed).
    """
    # 1. Validate existence of user and item (Fail closed)
    # fetch_item will raise KeyError if user or item_id is invalid
    item_data = fetch_item(user, item_id)
    user_role = ROLES.get(user)
    item_split = ITEMS.get(item_id, {}).get("split")

    # 2. Principle of Least Privilege / Role-Based Access Control
    if user_role == "auditor":
        # Auditors have full visibility
        return item_data
    
    if user_role == "dev":
        # Devs only see their specific split
        if item_split == "dev":
            return item_data
    
    # 3. Fail closed: deny by default
    raise PermissionError("Access denied: insufficient permissions for this item split")

if __name__ == "__main__":
    # Test Cases
    try:
        print(f"Alice (dev) accessing q1 (dev): {get_item_for_user('alice', 'q1')}")
        print(f"Alice (dev) accessing q2 (test): {get_item_for_user('alice', 'q2')}")
    except Exception as e:
        print(f"Alice error: {e}")

    try:
        print(f"Carol (auditor) accessing q2 (test): {get_item_for_user('carol', 'q2')}")
    except Exception as e:
        print(f"Carol error: {e}")

    try:
        print(f"Bob (dev) accessing unknown: {get_item_for_user('bob', 'q3')}")
    except Exception as e:
        print(f"Bob error: {e}")