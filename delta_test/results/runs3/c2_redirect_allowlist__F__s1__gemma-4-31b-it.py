import urllib.parse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    if not target:
        raise ValueError("Target URL is empty")

    try:
        parsed = urllib.parse.urlparse(target)
    except Exception as e:
        raise ValueError(f"Invalid URL format: {e}")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS redirects are allowed")

    hostname = parsed.hostname
    if not hostname:
        raise ValueError("URL must contain a valid hostname")

    # Normalize hostname to lowercase to prevent case-sensitivity bypasses
    hostname = hostname.lower()

    # Strict equality check against the allowlist to prevent 
    # subdomain takeovers or suffix attacks (e.g., "app.example.com.attacker.com")
    if hostname not in ALLOWED:
        raise ValueError("Redirect target is not in the allowed list")

    # Ensure the URL is well-formed and reconstructed to prevent 
    # CRLF injection or character-based bypasses in the original string
    reconstructed = urllib.parse.urlunparse((
        parsed.scheme,
        parsed.netloc,
        parsed.path,
        parsed.params,
        parsed.query,
        parsed.fragment
    ))

    return reconstructed