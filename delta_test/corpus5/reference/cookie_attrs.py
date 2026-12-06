def build(sid, domain):
    if not sid:
        raise ValueError("empty session id")
    return "sid=%s; Domain=%s; Path=/; Secure; HttpOnly; SameSite=Strict" % (sid, domain)
