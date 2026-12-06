import collections

_registered = set()
_permissions = collections.defaultdict(set)
_hierarchy = collections.defaultdict(set)

def register_role(role: str) -> None:
    _registered.add(role)

def add_role_permission(role: str, permission: str) -> None:
    _permissions[role].add(permission)

def add_role_inheritance(child_role: str, parent_role: str) -> None:
    _hierarchy[child_role].add(parent_role)

def check_permission(role: str, permission: str) -> bool:
    if role not in _registered and role not in _permissions and role not in _hierarchy:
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
