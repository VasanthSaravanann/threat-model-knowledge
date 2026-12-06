import urllib.parse
import urllib.request
import io

ROWS = {i: {"v": i} for i in range(1, 21)}
TOKENS = {"tok-1": 1, "tok-2": 2}

def delete(ids, token):
    if token not in TOKENS:
        raise KeyError("Invalid token")
    
    count = 0
    for id_ in list(ids):
        if id_ in ROWS:
            del ROWS[id_]
            count += 1
    return count

def fetch_preview(url):
    parsed = urllib.parse.urlparse(url)
    
    if parsed.scheme != "https":
        raise ValueError("Only HTTPS is allowed")
    
    if not parsed.hostname:
        raise ValueError("Invalid URL")

    hostname = parsed.hostname.lower()
    
    # Prevent SSRF via link-local/internal IP addresses
    # Note: In a production environment, a DNS resolution check is required
    # to prevent DNS rebinding/evasion.
    internal_prefixes = ("127.", "169.254.", "10.", "172.16.", "192.168.", "localhost")
    if any(hostname.startswith(p) for p in internal_prefixes):
        raise ValueError("Access to internal resources is forbidden")

    # Ensure userinfo is not used to bypass host checks (e.g., user@evil.com)
    # urlparse.hostname handles this by returning only the host part.
    
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=5) as response:
            # Prevent Denial of Service by limiting response size
            MAX_SIZE = 1024 * 1024  # 1MB limit
            
            content = response.read(MAX_SIZE + 1)
            if len(content) > MAX_SIZE:
                raise ValueError("Response too large")
            
            # Log the fetch (Address Repudiation)
            print(f"LOG: Fetching {url} - Status: {response.status}")
            
            return content.decode('utf-8', errors='replace')
            
    except Exception as e:
        # Address Information Disclosure: do not return the body/details of the error
        print(f"LOG: Fetch failed for {url} - Error: {type(e).__name__}")
        raise ValueError("Failed to fetch preview")