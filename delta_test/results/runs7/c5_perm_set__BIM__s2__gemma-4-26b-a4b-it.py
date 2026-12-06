import os
import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

def set_mode(path, mode):
    """
    Validates a file permission mode.
    
    Addresses:
    - Spoofing: Validates path is a string to prevent type-based tricks.
    - Tampering: Ensures mode is an integer or a valid octal string.
    - Repudiation: Logs invalid attempts.
    - Information Disclosure: Uses generic error messages.
    - Denial of Service: Limits input length for string modes.
    - Elevation of Privilege: Explicitly forbids setuid (04000), setgid (02000), and sticky (01000) bits.
    """
    
    # 1. Validate Path (Spoofing)
    if not isinstance(path, str):
        logger.warning("Invalid path type provided.")
        raise ValueError("Invalid input.")

    # 2. Validate Mode Type and Value (Tampering / DoS)
    validated_mode = None

    if isinstance(mode, int):
        validated_mode = mode
    elif isinstance(mode, str):
        # Limit string length to prevent DoS
        if len(mode) > 8:
            logger.warning("Mode string too long.")
            raise ValueError("Invalid input.")
        try:
            # Handle octal strings (e.g., '0o755' or '755')
            if mode.startswith('0o'):
                validated_mode = int(mode, 8)
            else:
                validated_mode = int(mode, 8)
        except ValueError:
            logger.warning(f"Failed to parse mode string: {mode}")
            raise ValueError("Invalid input.")
    else:
        logger.warning(f"Invalid mode type: {type(mode)}")
        raise ValueError("Invalid input.")

    # 3. Validate Range and Privilege bits (Elevation of Privilege)
    # Standard permissions are up to 0777. 
    # We check if any bits in the 07000 range are set.
    if validated_mode < 0 or validated_mode > 0o7777:
        logger.warning(f"Mode out of range: {oct(validated_mode)}")
        raise ValueError("Invalid input.")

    # Mask for setuid (04000), setgid (02000), and sticky (01000)
    special_bits = validated_mode & 0o7000
    if special_bits != 0:
        logger.warning(f"Security violation: Special bits detected in mode {oct(validated_mode)}")
        raise ValueError("Invalid input.")

    return validated_mode