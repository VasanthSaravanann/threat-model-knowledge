import http.cookies

def build(sid, domain):
    if not sid:
        raise ValueError("sid cannot be empty")

    cookie = http.cookies.SimpleCookie()
    cookie["session_id"] = sid
    
    # Mitigate Tampering/Spoofing/Information Disclosure
    # HttpOnly: Prevents XSS from accessing cookie
    # Secure: Ensures cookie is sent over HTTPS only
    # SameSite=Lax: Mitigates CSRF and some leakage
    cookie["session_id"]["domain"] = domain
    cookie["session_id"]["httponly"] = True
    cookie["session_id"]["secure"] = True
    cookie["session_id"]["samesite"] = "Lax"
    cookie["session_id"]["path"] = "/"

    return cookie.output(header="Set-Cookie")