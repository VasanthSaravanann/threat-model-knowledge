import csv
import io
from collections import Counter

def export(rows, fields):
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue().strip()

def aggregate(rows, key):
    return dict(Counter(row[key] for row in rows if key in row))

# Security remediations for the described threat model:
# 1. Elevation of privilege (share): Validate that the caller has sufficient privileges 
#    to grant the requested role and ensure they cannot grant a role higher than their own.
# 2. Tampering (role string): Use an Enum or a strictly defined whitelist of allowed 
#    role strings to prevent injection of arbitrary values that affect sorting.
# 3. Elevation of privilege (unshare): Implement authorization checks to ensure only 
#    owners or administrators can revoke access.
# 4. Denial of service (ACL growth): Implement limits on the number of grantees 
#    allowed per resource.
# 5. Repudiation (attribution): Ensure every share/unshare operation is logged with 
#    the identity of the actor and a timestamp.
# 6. Information disclosure (ACL dump): Implement field-level filtering or 
#    scoped views so that a viewer cannot see the full list of other grantees.