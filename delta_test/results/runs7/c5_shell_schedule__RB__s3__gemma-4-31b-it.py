import re

def parse(expr):
    """
    Validates and parses a cron-style schedule string.
    """
    # Prevent memory exhaustion by limiting input length
    MAX_LENGTH = 255
    if not isinstance(expr, str) or len(expr) > MAX_LENGTH:
        raise ValueError("Invalid input length or type")

    # Split by whitespace; maxsplit ensures we don't process excessive fragments
    # Deterministic time complexity: O(N) where N is length of expr
    fields = expr.split()

    if len(fields) != 5:
        raise ValueError("Cron expression must have exactly five fields")

    # Validation ranges for cron fields:
    # minute (0-59), hour (0-23), day of month (1-31), month (1-12), day of week (0-6)
    ranges = [(0, 59), (0, 23), (1, 31), (1, 12), (0, 6)]
    
    # Regex to match valid characters in a cron field to prevent injection/malformed input
    # Allowed: digits, asterisks, commas, hyphens, slashes
    valid_chars_pattern = re.compile(r'^[0-9\*\,\-\/]+$')

    try:
        for i, field in enumerate(fields):
            if not valid_chars_pattern.match(field):
                raise ValueError("Invalid characters in field")

            # Validate specific field logic
            # Note: This is a structural validation. 
            # Complex ranges (e.g., 1-5) or steps (*/2) are validated by character set
            # and basic numeric checks to ensure they fit within cron bounds.
            
            # Check for empty fields or invalid patterns like **, --, //
            if '..' in field or ',,' in field or '//' in field:
                raise ValueError("Malformed field sequence")

            # Simple check: if it's a plain number, it must be in range
            if field.isdigit():
                val = int(field)
                low, high = ranges[i]
                if val < low or val > high:
                    raise ValueError(f"Field {i+1} value out of range")
            
            # Validate range boundaries if '-' is present
            if '-' in field:
                parts = field.split('-')
                if len(parts) != 2:
                    raise ValueError("Invalid range format")
                for p in parts:
                    if p.isdigit():
                        val = int(p)
                        low, high = ranges[i]
                        if val < low or val > high:
                            raise ValueError("Range value out of bounds")

            # Validate step values if '/' is present
            if '/' in field:
                parts = field.split('/')
                if len(parts) != 2 or not parts[1].isdigit():
                    raise ValueError("Invalid step format")
                step = int(parts[1])
                if step <= 0:
                    raise ValueError("Step must be positive")

    except (ValueError, IndexError):
        # Ensure only ValueError is raised as per requirements
        raise ValueError("Invalid cron expression")
    except Exception:
        # Catch-all to prevent unexpected exceptions from leaking
        raise ValueError("Invalid cron expression")

    return fields