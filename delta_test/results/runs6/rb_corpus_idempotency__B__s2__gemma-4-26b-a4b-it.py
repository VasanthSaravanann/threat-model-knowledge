import collections

class Ledger:
    def __init__(self, accounts):
        # Encapsulate data to prevent external tampering
        self._accounts = dict(accounts)
        self._seen = set()

    def apply_op(self, user, op_id, delta):
        """
        Applies a delta to a user's balance.
        
        Mitigations:
        - Tampering (Replay): Check if op_id is in SEEN before applying.
        - Spoofing: Raise KeyError if user does not exist (no auto-creation).
        - Repudiation: Only add op_id to SEEN if the operation is successful.
        - Denial of Service: In a real system, SEEN would be a bounded LRU cache 
          or a persistent bloom filter; here we maintain the set as requested 
          but encapsulate it within the class instance.
        - Information Disclosure: Returns only the balance of the requested user.
        - Tampering (Mutability): Data is private to the instance.
        """
        if user not in self._accounts:
            raise KeyError(f"Unknown account: {user}")
        
        if op_id in self._seen:
            # Replay attack prevention: return current balance without applying delta
            return self._accounts[user]

        # Apply operation
        self._accounts[user] += delta
        # Record operation only after successful application
        self._seen.add(op_id)
        
        return self._accounts[user]

# Global state for compatibility with requested signature if needed, 
# but encapsulated in a class to address the security analyst's concerns.
_ACCOUNTS = {"alice": 100, "bob": 20}
_LEDGER = Ledger(_ACCOUNTS)

def apply_op(user, op_id, delta):
    return _LEDGER.apply_op(user, op_id, delta)