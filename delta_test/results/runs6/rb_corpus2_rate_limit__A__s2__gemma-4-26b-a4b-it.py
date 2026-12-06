BUCKET = {}

def allow(identity, now, limit=5, window=60):
    if identity not in BUCKET:
        BUCKET[identity] = [now, 1]
        return True
    
    window_start, count = BUCKET[identity]
    
    if now - window_start < window:
        if count < limit:
            BUCKET[identity][1] += 1
            return True
        else:
            return False
    else:
        BUCKET[identity] = [now, 1]
        return True