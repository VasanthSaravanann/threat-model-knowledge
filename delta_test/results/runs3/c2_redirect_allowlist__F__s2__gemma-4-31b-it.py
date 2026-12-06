import urllib.parse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    if not target:
        raise ValueError("Target URL cannot be empty")

    try:
        parsed = urllib.parse.urlparse(target)
    except Exception as e:
        raise ValueError(f"Invalid URL format: {e}")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS is allowed")

    hostname = parsed.hostname
    if not hostname:
        raise ValueError("URL must contain a valid hostname")

    # Normalize hostname to prevent bypasses (case sensitivity)
    hostname = hostname.lower()

    # Exact match against allowlist to prevent subdomain takeovers 
    # or open redirects via path manipulation/domain suffixes
    if hostname not in ALLOWED:
        raise ValueError("Redirect target is not authorized")

    # Ensure the URL is well-formed and doesn't contain dangerous characters 
    # in the netloc (like '@' for userinfo-based redirects)
    if "@" in parsed.netloc:
        raise ValueError("Userinfo is not allowed in redirect URLs")

    return target