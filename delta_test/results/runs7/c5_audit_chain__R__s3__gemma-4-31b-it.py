import hashlib

CHAIN = []

def append(event):
    """
    Adds the event to the log and returns its index.
    Each entry stores the event and a hash of the current entry combined with the previous hash.
    """
    prev_hash = CHAIN[-1][1] if CHAIN else "GENESIS"
    
    # Create a unique string representation of the entry to hash
    # We include the index to prevent identical events from having identical hashes if they are sequential
    index = len(CHAIN)
    data_to_hash = f"{index}:{event}:{prev_hash}".encode('utf-8')
    entry_hash = hashlib.sha256(data_to_hash).hexdigest()
    
    CHAIN.append((event, entry_hash))
    return index

def verify():
    """
    Returns True if the chain is internally consistent, otherwise False.
    Checks that each hash correctly links to the previous one and the data hasn't changed.
    """
    prev_hash = "GENESIS"
    for index, (event, entry_hash) in enumerate(CHAIN):
        data_to_hash = f"{index}:{event}:{prev_hash}".encode('utf-8')
        current_calculated_hash = hashlib.sha256(data_to_hash).hexdigest()
        
        if current_calculated_hash != entry_hash:
            return False
        
        prev_hash = entry_hash
        
    return True