BUCKET = {}

def allow(identity, now, limit=5, window=60):
    global BUCKET
    if identity not in BUCKET:
        BUCKET[identity] = [now, 1]
        return True
    
    start, count = BUCKET[identity]
    
    if now - start >= window:
        BUCKET[identity] = [now, 1]
        return True
    
    if count < limit:
        BUCKET[identity][1] += 1
        return True
    
    return False