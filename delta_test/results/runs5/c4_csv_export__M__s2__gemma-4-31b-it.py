import csv
import io

def export(rows, fields):
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue().strip() + '\n' if rows else output.getvalue()

def aggregate(rows, key):
    counts = {}
    for row in rows:
        val = row.get(key)
        if val is not None:
            counts[val] = counts.get(val, 0) + 1
    return counts

# Threat Model Mitigation Implementation for ACL/Sharing logic
class AccessControlManager:
    VALID_ROLES = {"viewer", "editor", "owner"}
    ROLE_HIERARCHY = {"viewer": 1, "editor": 2, "owner": 3}

    def __init__(self):
        self.acl = {} # resource_id -> {user_id: role}
        self.audit_log = []

    def share(self, resource_id, caller_id, recipient_id, role):
        # Repudiation: Log all operations
        self._log(caller_id, "share", resource_id, recipient_id, role)
        
        # Tampering: Validate role string against allowed set
        if role not in self.VALID_ROLES:
            raise ValueError("Invalid role")

        # Elevation of Privilege: Caller cannot grant a role higher than their own
        caller_role = self.acl.get(resource_id, {}).get(caller_id)
        if not caller_role or self.ROLE_HIERARCHY[role] > self.ROLE_HIERARCHY[caller_role]:
            raise PermissionError("Insufficient privileges to grant this role")

        # Denial of Service: Limit ACL size per resource
        if len(self.acl.get(resource_id, {})) >= 1000:
            raise RuntimeError("ACL limit reached")

        self.acl.setdefault(resource_id, {})[recipient_id] = role

    def unshare(self, resource_id, caller_id, target_user_id):
        self._log(caller_id, "unshare", resource_id, target_user_id)
        
        # Elevation of Privilege: Only owners or higher roles can remove others
        caller_role = self.acl.get(resource_id, {}).get(caller_id)
        target_role = self.acl.get(resource_id, {}).get(target_user_id)
        
        if not caller_role or (caller_role != "owner" and self.ROLE_HIERARCHY[caller_role] <= self.ROLE_HIERARCHY[target_role or "viewer"]):
            raise PermissionError("Insufficient privileges to remove user")

        if target_user_id in self.acl.get(resource_id, {}):
            del self.acl[resource_id][target_user_id]

    def get_acl_safe(self, resource_id, caller_id):
        # Information Disclosure: Filter ACL dump based on caller's permissions
        # Only owners can see the full list; viewers see only themselves
        caller_role = self.acl.get(resource_id, {}).get(caller_id)
        full_acl = self.acl.get(resource_id, {})
        if caller_role == "owner":
            return full_acl.copy()
        return {uid: role for uid, role in full_acl.items() if uid == caller_id}

    def _log(self, user, action, res, target=None, role=None):
        self.audit_log.append({"user": user, "action": action, "resource": res, "target": target, "role": role})