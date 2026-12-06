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

def fetch_preview(url, max_size=1024 * 1024):
    parsed = urllib.parse.urlparse(url)
    
    if parsed.scheme != "https":
        raise ValueError("Only HTTPS is allowed")
    
    if parsed.username or parsed.password:
        raise ValueError("Userinfo is not allowed")
    
    if parsed.hostname in ("127.0.0.1", "localhost", "0.0.0.0", "169.254.169.254"):
        raise ValueError("Access to local/metadata endpoints is forbidden")

    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=5) as response:
            # Use a buffer to limit read size to prevent DoS
            content = response.read(max_size)
            if len(content) >= max_size:
                raise ValueError("Response too large")
            return content
    except Exception as e:
        # Log the error here in a real system (Repudiation fix)
        # Do not return the body/exception details to the user (Info Disclosure fix)
        raise ValueError("Failed to fetch preview")