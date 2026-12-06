import urllib.parse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    try:
        parsed = urllib.parse.urlparse(url)
        if not parsed.scheme or not parsed.netloc:
            raise ValueError("Invalid URL")
        
        # Address Downgrade: Enforce HTTPS
        if parsed.scheme != "https":
            raise ValueError("Only HTTPS is allowed")

        # Address SSRF: Strip userinfo to prevent @evil.com bypass
        # netloc can be user:pass@host:port. We only want the host/port.
        hostname = parsed.hostname
        port = parsed.port
        
        if not hostname or hostname not in ALLOWED:
            raise ValueError("Forbidden host")

        # Reconstruct sanitized URL to prevent discrepancies between check and fetch
        # This ensures we are fetching exactly what we validated
        sanitized_url = f"{parsed.scheme}://{hostname}{f':{port}' if port else ''}{parsed.path}"
        if parsed.query:
            sanitized_url += f"?{parsed.query}"
        if parsed.fragment:
            sanitized_url += f"#{parsed.fragment}"

        if sanitized_url not in FETCH:
            raise KeyError(f"URL not found in fetch harness")

        # Address DoS: In a real scenario, we would limit bytes read.
        # In this harness, we return the bytes provided.
        return FETCH[sanitized_url]

    except (ValueError, AttributeError) as e:
        # Address Information Disclosure: Do not return body/details of the error
        raise ValueError("Invalid or forbidden URL") from None
    except KeyError:
        raise
    except Exception:
        raise ValueError("An error occurred during fetch") from None