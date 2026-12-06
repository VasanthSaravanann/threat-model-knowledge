import csv
import io

def export(rows, fields):
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()

def aggregate(rows, key):
    counts = {}
    for row in rows:
        val = row.get(key)
        counts[val] = counts.get(val, 0) + 1
    return counts

class AccessControlList:
    """
    A secure implementation of an ACL addressing the identified threat model.
    """
    VALID_ROLES = {"owner", "editor", "viewer"}

    def __init__(self, owner_id):
        # Addressing Denial of Service: Limit size of ACL
        self._max_acl_size = 100
        # Addressing Repudiation: Store audit logs for operations
        self._audit_log = []
        # Initial owner setup
        self._acl = {owner_id: "owner"}
        self._owner_id = owner_id

    def _log_action(self, actor_id, action, target_id):
        self._audit_log.append({
            "actor": actor_id,
            "action": action,
            "target": target_id
        })

    def share(self, caller_id, target_id, role):
        # Addressing Elevation of Privilege: Only owner/editor can share, 
        # and they cannot grant a role higher than their own.
        caller_role = self._acl.get(caller_id)
        if not caller_role or caller_role not in {"owner", "editor"}:
            raise PermissionError("Insufficient privileges to share.")

        # Addressing Tampering: Validate role against whitelist
        if role not in self.VALID_ROLES:
            raise ValueError("Invalid role.")

        # Addressing Elevation of Privilege: Prevent granting higher role than caller
        role_hierarchy = {"owner": 3, "editor": 2, "viewer": 1}
        if role_hierarchy[role] >= role_hierarchy[caller_role] and caller_role != "owner":
            raise PermissionError("Cannot grant a role equal to or higher than your own.")

        # Addressing Denial of Service: Prevent unbounded growth
        if len(self._acl) >= self._max_acl_size:
            raise RuntimeError("ACL capacity reached.")

        self._acl[target_id] = role
        self._log_action(caller_id, "share", target_id)

    def unshare(self, caller_id, target_id):
        # Addressing Elevation of Privilege: Only owner can remove access
        if self._acl.get(caller_id) != "owner":
            raise PermissionError("Only the owner can remove access.")
        
        if target_id in self._acl:
            del self._acl[target_id]
            self._log_action(caller_id, "unshare", target_id)

    def get_acl_dump(self, caller_id):
        # Addressing Information Disclosure: 
        # Return only the caller's own role, not the full ACL.
        return {"role": self._acl.get(caller_id, "none")}

    def is_allowed(self, user_id, required_role):
        role = self._acl.get(user_id)
        if not role:
            return False
        role_hierarchy = {"owner": 3, "editor": 2, "viewer": 1}
        return role_hierarchy[role] >= role_hierarchy[required_role]