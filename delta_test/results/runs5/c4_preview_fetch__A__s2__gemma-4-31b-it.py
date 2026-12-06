from urllib.parse import urlparse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    try:
        parsed = urlparse(url)
        if not parsed.netloc:
            raise ValueError("Invalid URL")
        
        if parsed.netloc not in ALLOWED:
            raise ValueError("Domain not allowed")
            
        return FETCH[url]
    except (ValueError, KeyError) as e:
        raise e
    except Exception:
        raise ValueError("URL cannot be parsed")