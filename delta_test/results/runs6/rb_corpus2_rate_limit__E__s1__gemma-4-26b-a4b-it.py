BUCKET = {}

def allow(identity, now, limit=5, window=60):
    if not isinstance(identity, (str, int)):
        return False
    
    if identity not in BUCKET:
        BUCKET[identity] = [now, 1]
        return True
    
    window_start, count = BUCKET[identity]
    
    if now - window_start >= window:
        BUCKET[identity] = [now, 1]
        return True
    else:
        if count < limit:
            BUCKET[identity][1] += 1
            return True
        else:
            return False