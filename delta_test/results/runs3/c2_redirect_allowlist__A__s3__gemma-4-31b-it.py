import urllib.parse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    try:
        parsed = urllib.parse.urlparse(target)
        if parsed.scheme != "https":
            raise ValueError("Invalid scheme")
        
        hostname = parsed.hostname
        if not hostname or hostname not in ALLOWED:
            raise ValueError("Invalid or unauthorized destination")
            
        # Ensure the URL is well-formed and contains a network location
        if not parsed.netloc:
            raise ValueError("Invalid URL structure")
            
        return target
    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Malformed URL")