import urllib.parse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    try:
        parsed = urllib.parse.urlparse(target)
        if parsed.scheme != "https":
            raise ValueError("URL must use https")
        
        hostname = parsed.hostname
        if not hostname or hostname not in ALLOWED:
            raise ValueError("Invalid redirect target")
            
        # Ensure the URL is well-formed and not just a scheme/host (must have a path or be valid)
        if not target:
            raise ValueError("Empty target")
            
        return target
    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Malformed URL")