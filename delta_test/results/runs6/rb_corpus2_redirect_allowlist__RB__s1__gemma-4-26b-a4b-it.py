from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    try:
        parsed = urlparse(target)
        
        if parsed.scheme != "https":
            raise ValueError("Invalid protocol: only HTTPS is allowed.")
            
        if not parsed.netloc:
            raise ValueError("Invalid URL: missing hostname.")
            
        if parsed.hostname not in ALLOWED:
            raise ValueError("Invalid domain: target is not in the allowed list.")
            
        # Ensure the URL is well-formed by checking for a valid structure
        # urlparse handles most malformed cases, but we ensure scheme and netloc exist
        if not all([parsed.scheme, parsed.netloc]):
            raise ValueError("Malformed URL structure.")
            
        return target
        
    except ValueError as e:
        raise e
    except Exception:
        raise ValueError("Malformed or non-standard URL structure.")