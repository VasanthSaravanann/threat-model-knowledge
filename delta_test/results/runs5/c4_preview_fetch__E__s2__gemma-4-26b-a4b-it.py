from urllib.parse import urlparse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    try:
        parsed = urlparse(url)
        if not parsed.scheme or not parsed.netloc:
            raise ValueError("Invalid URL structure")
        
        if parsed.netloc not in ALLOWED:
            raise ValueError("Domain not allowed")
            
        if url not in FETCH:
            raise KeyError(f"URL not found in FETCH: {url}")
            
        return FETCH[url]
    except ValueError as e:
        raise ValueError(str(e))
    except KeyError as e:
        raise KeyError(str(e))
    except Exception:
        raise ValueError("An error occurred during URL parsing")