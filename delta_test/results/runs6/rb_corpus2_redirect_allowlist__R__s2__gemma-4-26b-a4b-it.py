from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    parsed = urlparse(target)
    
    if parsed.scheme != "https":
        raise ValueError("Invalid scheme")
    
    if not parsed.netloc:
        raise ValueError("Invalid URL")
        
    if parsed.username or parsed.password:
        raise ValueError("User information in authority is not allowed")
        
    if parsed.hostname not in ALLOWED:
        raise ValueError("Host not in allow-list")
        
    return target