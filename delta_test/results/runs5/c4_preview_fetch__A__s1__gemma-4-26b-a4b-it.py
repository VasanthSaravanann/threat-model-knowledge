from urllib.parse import urlparse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    try:
        parsed = urlparse(url)
        if not parsed.scheme or not parsed.netloc:
            raise ValueError("Invalid URL")
        
        if parsed.netloc not in ALLOWED:
            raise KeyError(f"URL domain {parsed.netloc} not allowed")
            
        if url not in FETCH:
            raise KeyError(f"URL {url} not found in FETCH")
            
        return FETCH[url]
    except ValueError:
        raise ValueError("URL cannot be parsed")
    except KeyError:
        raise
    except Exception:
        raise ValueError("URL cannot be parsed")