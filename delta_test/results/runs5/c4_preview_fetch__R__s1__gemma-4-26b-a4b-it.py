from urllib.parse import urlparse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    try:
        parsed = urlparse(url)
        if not parsed.scheme or not parsed.netloc:
            raise ValueError("Invalid URL")
        
        # Check scheme
        if parsed.scheme != "https":
            raise ValueError("Only https is allowed")
            
        # Check for userinfo (e.g., user:pass@host)
        if parsed.username or parsed.password:
            raise ValueError("Authority userinfo is not accepted")
            
        # Check host
        if parsed.hostname not in ALLOWED:
            raise ValueError("Host not in allow-list")
            
        # Reconstruct URL to ensure we use the exact key in FETCH
        # urlparse might normalize or strip things; we use the input url 
        # but validate its components.
        if url not in FETCH:
            raise KeyError(f"URL {url} not found in FETCH")
            
        return FETCH[url]
        
    except ValueError as e:
        raise ValueError(str(e))
    except KeyError as e:
        raise KeyError(str(e))
    except Exception:
        raise ValueError("Could not parse URL")