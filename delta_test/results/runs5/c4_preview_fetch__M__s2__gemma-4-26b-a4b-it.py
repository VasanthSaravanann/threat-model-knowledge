import urllib.parse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    """
    Fetches a remote preview from a predefined dictionary.
    
    Addresses threats:
    - Information disclosure: Validates against ALLOWED list to prevent SSRF/unauthorized access.
    - Denial of service: Uses limited parsing and prevents unbounded processing.
    - Information disclosure: Generic error messages prevent leaking internal state/queries.
    """
    if not isinstance(url, str):
        raise ValueError("Invalid URL type")

    # Limit URL length to mitigate DoS on parser
    if len(url) > 2048:
        raise ValueError("URL too long")

    try:
        parsed = urllib.parse.urlparse(url)
        
        # Validate scheme and netloc
        if parsed.scheme not in ("http", "https"):
            raise ValueError("Invalid scheme")
            
        if parsed.netloc not in ALLOWED:
            raise ValueError("Access to requested host is denied")
            
        # Ensure path is not empty to prevent certain directory traversal/misinterpretations
        if not parsed.path or parsed.path == "/":
            raise ValueError("Invalid path")

        # Reconstruct normalized URL to prevent bypasses via encoding tricks
        normalized_url = parsed._replace(fragment="").geturl()
        
        if normalized_url not in FETCH:
            raise KeyError("Resource not found")
            
        return FETCH[normalized_url]

    except (urllib.parse.ParseError, AttributeError):
        # Generic error to prevent information disclosure via error echoing
        raise ValueError("Invalid URL format")
    except KeyError:
        # Re-raise KeyError as specified
        raise
    except Exception:
        # Catch-all to prevent leaking internal implementation details
        raise ValueError("An error occurred during fetch")