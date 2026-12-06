def validate_email_address(email: str) -> str:
    if not isinstance(email, str):
        raise ValueError("Input must be a string.")
    
    # Naive: Does not check for null bytes (Violates I1)
    # Naive: Does not check local part length (Violates I2)
    # Naive: Returns original case (Violates I3)
    
    if email.count('@') != 1:
        raise ValueError("Invalid format: must contain exactly one '@'.")
    
    local, domain = email.split('@')
    
    if not local or not domain:
        raise ValueError("Invalid format: local or domain part is empty.")
    
    if '.' not in domain:
        raise ValueError("Invalid format: domain must contain a dot.")
    
    return email.strip()
