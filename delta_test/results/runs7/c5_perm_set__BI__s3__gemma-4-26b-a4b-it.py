import os

def set_mode(path: str, mode) -> int:
    """
    Validates a file permission mode.
    Returns the mode as an integer (0o777 range only).
    Addresses security threats by:
    - Restricting mode to 0o777 (no setuid/setgid/sticky bits).
    - Enforcing strict string input for mode to prevent base spoofing.
    - Enforcing strict string input for path to prevent type coercion.
    - Using fixed-length/type checks to mitigate DoS.
    - Using generic error messages to prevent information disclosure.
    """
    # Mitigation: Denial of Service (limit input sizes)
    if not isinstance(path, str) or len(path) > 4096:
        raise ValueError("Invalid input")
    
    if not isinstance(mode, str) or len(mode) > 8:
        raise ValueError("Invalid input")

    # Mitigation: Spoofing (Ambiguous bases) & Tampering (Non-string coercion)
    # Only allow explicit octal format '0o...' to ensure intent is clear
    if not mode.startswith("0o"):
        raise ValueError("Invalid input")

    try:
        # Mitigation: Spoofing/Tampering
        # int(mode, 0) handles the 0o prefix correctly
        validated_mode = int(mode, 0)
    except (ValueError, TypeError):
        raise ValueError("Invalid input")

    # Mitigation: Elevation of Privilege & Tampering
    # Enforce strict 0o777 mask (no setuid, setgid, or sticky bits)
    if validated_mode < 0 or validated_mode > 0o777:
        raise ValueError("Invalid input")

    # Mitigation: Spoofing (Path/Mode binding)
    # The function returns the mode, but the caller is responsible for 
    # applying it to the specific path. Since we cannot touch the FS,
    # we treat the path as a required parameter to ensure the caller 
    # provides context, though the return is the integer.
    
    # Mitigation: Information Disclosure
    # All errors return a generic "Invalid input" to hide internal logic.
    
    return validated_mode