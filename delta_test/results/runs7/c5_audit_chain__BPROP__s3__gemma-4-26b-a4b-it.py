import hashlib

CHAIN = []

def append(event):
    if not CHAIN:
        prev_hash = "0" * 64
    else:
        prev_hash = CHAIN[-1]["hash"]
    
    entry = {
        "event": event,
        "prev_hash": prev_hash,
        "hash": ""
    }
    
    entry_content = f"{entry['event']}{entry['prev_hash']}"
    entry["hash"] = hashlib.sha256(entry_content.encode()).hexdigest()
    
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    if not CHAIN:
        return True
    
    for i in range(len(CHAIN)):
        current = CHAIN[i]
        
        # I1: Check if the event or hash itself was tampered with
        expected_content = f"{current['event']}{current['prev_hash']}"
        expected_hash = hashlib.sha256(expected_content.encode()).hexdigest()
        if current["hash"] != expected_hash:
            return False
            
        # I2 & I3: Check continuity and ordering via prev_hash
        if i == 0:
            if current["prev_hash"] != "0" * 64:
                return False
        else:
            prev = CHAIN[i-1]
            if current["prev_hash"] != prev["hash"]:
                return False
                
    return True