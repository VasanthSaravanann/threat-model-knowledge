from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    """
    Validates that the target is a well-formed HTTPS URL and belongs to the allowed domains.
    """
    if not isinstance(target, str):
        raise ValueError("Target must be a string.")

    # Bound input size to prevent DoS via extremely large strings
    if len(target) > 2048:
        raise ValueError("Target URL exceeds maximum length.")

    try:
        parsed = urlparse(target)
    except Exception:
        raise ValueError("Invalid URL format.")

    # Ensure scheme is strictly https
    if parsed.scheme != "https":
        raise ValueError("Only HTTPS protocol is allowed.")

    # Ensure hostname is present and matches the allow-list
    # parsed.hostname handles normalization (e.g., lowercase)
    if not parsed.hostname or parsed.hostname not in ALLOWED:
        raise ValueError("Target domain is not permitted.")

    # Ensure there is no userinfo (e.g., https://user:pass@app.example.com)
    # This prevents certain types of phishing/credential bypasses
    if parsed.username or parsed.password:
        raise ValueError("URLs containing credentials are not allowed.")

    return target