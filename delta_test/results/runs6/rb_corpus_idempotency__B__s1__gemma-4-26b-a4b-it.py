import collections

class Ledger:
    def __init__(self, initial_accounts):
        self._accounts = dict(initial_accounts)
        self._seen = set()

    def apply_op(self, user, op_id, delta):
        if op_id in self._seen:
            raise ValueError("Operation already processed")
        
        if user not in self._accounts:
            raise KeyError("Unknown account")

        self._seen.add(op_id)
        self._accounts[user] += delta
        return self._accounts[user]

    def get_balance(self, user):
        if user not in self._accounts:
            raise KeyError("Unknown account")
        return self._accounts[user]

# To address DoS (unbounded SEEN), a real system would use a TTL cache or Bloom Filter.
# To address Information Disclosure, we return only the specific user's balance.
# To address Tampering (mutability), we encapsulate the dict inside a class.
# To address Spoofing, we strictly raise KeyError for unknown users.
# To address Replay, we check the op_id before applying.
# To address Repudiation, we only add op_id to SEEN if the operation succeeds.

def apply_op(user, op_id, delta, ledger):
    return ledger.apply_op(user, op_id, delta)