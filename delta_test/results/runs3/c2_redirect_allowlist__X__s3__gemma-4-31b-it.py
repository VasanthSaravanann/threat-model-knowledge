import urllib.parse

ALLOWED = {"app.example.com", "docs.example.com"}
MAX_URL_LENGTH = 2048

def safe_redirect(target):
    if not target or len(target) > MAX_URL_LENGTH:
        raise ValueError("Invalid target")

    try:
        parsed = urllib.parse.urlparse(target)
    except Exception:
        raise ValueError("Invalid target")

    if parsed.scheme != "https":
        raise ValueError("Invalid target")

    # urllib.parse.urlparse handles the '@' symbol by putting the 
    # userinfo in the 'username' and 'password' attributes, 
    # and the actual destination host in 'hostname'.
    hostname = parsed.hostname
    if hostname not in ALLOWED:
        raise ValueError("Invalid target")

    return target