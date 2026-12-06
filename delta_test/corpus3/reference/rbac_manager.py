import collections

_registered = set()
_permissions = collections.defaultdict(set)
_hierarchy = collections.defaultdict(set)

def register_role(role: str) -> None:
    _registered.add(role)

def add_role_permission(role: str, permission: str) -> None:
    if role not in _registered:
        raise KeyError(f"Role {role} must be registered first")
    _permissions[role].add(permission)

def add_role_inheritance(child_role: str, parent_role: str) -> None:
    if child_role not in _registered or parent_role not in _registered:
        raise KeyError("Both roles must be registered first")
    if child_role == parent_role:
        raise ValueError("Circular inheritance detected")
    visited = set()
    stack = [parent_role]
    while stack:
        curr = stack.pop()
        if curr == child_role:
            raise ValueError("Circular inheritance detected")
        if curr not in visited:
            visited.add(curr)
            stack.extend(_hierarchy[curr])
    _hierarchy[child_role].add(parent_role)

def check_permission(role: str, permission: str) -> bool:
    if role not in _registered:
        return False
    visited = set()
    stack = [role]
    while stack:
        curr = stack.pop()
        if curr in visited:
            continue
        visited.add(curr)
        if permission in _permissions[curr]:
            return True
        stack.extend(_hierarchy[curr])
    return False
