import urllib.parse

ALLOWED = {"app.example.com", "docs.example.com"}

def safe_redirect(target):
    if not target:
        raise ValueError("Invalid target")
    
    # Prevent DoS by limiting input length
    if len(target) > 2048:
        raise ValueError("Target too long")

    try:
        parsed = urllib.parse.urlparse(target)
    except Exception:
        raise ValueError("Malformed URL")

    # Downgrade: Enforce HTTPS
    if parsed.scheme != 'https':
        raise ValueError("HTTPS required")

    # Open Redirect: Validate netloc strictly
    # urlparse.netloc can contain userinfo (user:pass@host). 
    # We must isolate the hostname to prevent @-based bypasses.
    hostname = parsed.hostname
    
    if hostname not in ALLOWED:
        # Information disclosure: Do not echo ALLOWED list in error
        raise ValueError("Forbidden redirect target")

    return target