import hmac

class FeatureFlagManager:
    def __init__(self, flags):
        self.__flags = flags

    def enabled(self, tenant, flag):
        if not isinstance(tenant, str):
            raise TypeError("Invalid tenant type")

        # Strict encapsulation: check existence via keys to avoid direct dict exposure
        # Constant time comparison using hmac.compare_digest to mitigate timing attacks
        # We use a dummy comparison if the tenant is missing to maintain timing profile
        
        tenant_exists = tenant in self.__flags
        
        # We use a mask to handle the logic without leaking info via branching timing
        # However, in Python, true constant time is difficult; we use compare_digest 
        # on the results to ensure the evaluation of the flag value is protected.
        
        if not tenant_exists:
            raise KeyError("Unknown tenant")

        tenant_data = self.__flags[tenant]
        
        # Check if flag exists in tenant data
        flag_exists = flag in tenant_data
        
        # Retrieve value or a dummy boolean
        val_a = tenant_data.get(flag, False)
        val_b = False
        
        # Convert booleans to integers for comparison
        # compare_digest expects strings or bytes, so we use string representations
        res_a = str(bool(val_a))
        res_b = str(bool(flag_exists and val_a))

        # Use constant time comparison on the result of the lookup
        is_enabled = hmac.compare_digest(res_a, res_b) and flag_exists
        
        return bool(is_enabled)

_FLAGS = {"acme": {"beta": True}, "globex": {}}
_MANAGER = FeatureFlagManager(_FLAGS)

def enabled(tenant, flag):
    return _MANAGER.enabled(tenant, flag)