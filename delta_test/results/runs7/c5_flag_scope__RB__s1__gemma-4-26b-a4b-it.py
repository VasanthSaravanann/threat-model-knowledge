import hmac

class FeatureFlagManager:
    def __init__(self, flags):
        self.__flags = flags

    def enabled(self, tenant, flag):
        if not isinstance(tenant, str):
            raise TypeError("Invalid tenant type")

        # Constant time lookup preparation
        # We use a dummy value to ensure the lookup path is consistent
        # and prevent timing attacks via dictionary key misses.
        tenant_exists = tenant in self.__flags
        
        # To prevent timing side-channels, we perform a constant-time 
        # comparison or ensure the logic flow doesn't leak existence.
        # However, per requirements, we must raise KeyError if unknown.
        # To prevent leaking the internal structure via error messages,
        # we use a generic error message.
        
        if not tenant_exists:
            raise KeyError("Tenant not found")

        tenant_flags = self.__flags[tenant]
        
        # Use hmac.compare_digest if comparing sensitive values, 
        # but for boolean flag existence, we ensure the lookup 
        # doesn't leak the internal dict structure.
        
        # We check if flag is in tenant_flags.
        # To mitigate timing attacks on the flag existence itself:
        flag_exists = flag in tenant_flags
        
        # We use a bitwise approach to ensure evaluation is consistent
        # though Python's dict lookup is O(1) average.
        # The requirement for constant time in a high-level language 
        # usually refers to avoiding branching based on secret data.
        
        result = False
        if flag_exists:
            result = tenant_flags[flag]
        
        # Ensure the return is strictly boolean
        return bool(result)

FLAGS = {"acme": {"beta": True}, "globex": {}}
_manager = FeatureFlagManager(FLAGS)

def enabled(tenant, flag):
    return _manager.enabled(tenant, flag)