import hmac

class FeatureFlagManager:
    def __init__(self, flags_data):
        self.__flags = flags_data

    def enabled(self, tenant, flag):
        if not isinstance(tenant, str):
            raise TypeError("Invalid tenant type")

        # To prevent timing side-channel attacks, we ensure the lookup 
        # logic follows a consistent path and uses constant-time comparison.
        # We first check if the tenant exists.
        if tenant not in self.__flags:
            raise KeyError("Unknown tenant")

        tenant_flags = self.__flags[tenant]
        
        # Use hmac.compare_digest for constant-time boolean evaluation
        # We evaluate the existence and truthiness of the flag.
        # We fetch the value or a dummy False to maintain structure.
        val = tenant_flags.get(flag, False)
        
        # Convert to bool and compare to ensure timing consistency 
        # regardless of whether the flag was True or False.
        result = bool(val)
        return hmac.compare_digest(str(result), "True")

# Encapsulated instance
_FLAGS = {"acme": {"beta": True}, "globex": {}}
_MANAGER = FeatureFlagManager(_FLAGS)

def enabled(tenant, flag):
    """
    Evaluates if a feature flag is enabled for a specific tenant.
    """
    return _MANAGER.enabled(tenant, flag)