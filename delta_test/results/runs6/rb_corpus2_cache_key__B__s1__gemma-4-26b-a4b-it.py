import hashlib
import logging
import json

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

def cache_key(tenant: str, resource: dict, version: int = 1) -> str:
    """
    Generates a secure, collision-resistant cache key.
    
    Addresses:
    - Cache poisoning (tenant): Tenant is included in the hashed payload.
    - Cache poisoning (delimiter): Uses JSON serialization to prevent delimiter collisions.
    - DoS (unbounded): Uses SHA-256 to ensure fixed-length output regardless of input size.
    - Tampering: version is required/explicitly handled.
    - Information disclosure: Returns a hash rather than raw resource data.
    """
    # Ensure version is explicitly handled to prevent silent tampering
    if not isinstance(version, int):
        raise ValueError("Version must be an integer")

    # Construct a structured payload to prevent delimiter collision (e.g., 'a:b' vs 'a', 'b')
    # and to ensure the tenant is strictly bound to the resource.
    payload = {
        "t": str(tenant),
        "v": version,
        "r": resource
    }

    try:
        # sort_keys ensures deterministic serialization for the same dictionary
        serialized_payload = json.dumps(payload, sort_keys=True)
    except (TypeError, ValueError) as e:
        logger.error(f"Failed to serialize resource for key generation: {e}")
        raise

    # Use SHA-256 to produce a fixed-length key (prevents DoS via unbounded keys)
    # and to prevent Information Disclosure (hides the raw resource content)
    key_hash = hashlib.sha256(serialized_payload.encode('utf-8')).hexdigest()

    # Log the action for auditability (addressing Repudiation)
    # Note: We log the hash, not the raw resource, to avoid leaking sensitive data in logs.
    logger.debug(f"Generated cache key for tenant {tenant}: {key_hash}")

    return key_hash