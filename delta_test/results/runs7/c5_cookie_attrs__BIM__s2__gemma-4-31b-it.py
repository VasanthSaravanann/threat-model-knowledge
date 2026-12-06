import http.cookies

def build(sid, domain):
    if not sid:
        raise ValueError("Session ID cannot be empty")
    
    cookie = http.cookies.SimpleCookie()
    cookie['session_id'] = sid
    
    # Secure the cookie to mitigate threats:
    # HttpOnly: Prevents XSS/Information Disclosure via JS
    # Secure: Prevents leakage over plaintext HTTP
    # SameSite=Lax: Mitigates CSRF/Spoofing
    cookie['session_id']['domain'] = domain
    cookie['session_id']['httponly'] = True
    cookie['session_id']['secure'] = True
    cookie['session_id']['samesite'] = 'Lax'
    cookie['session_id']['path'] = '/'
    
    return cookie.output()