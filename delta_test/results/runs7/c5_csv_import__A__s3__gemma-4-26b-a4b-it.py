def parse(text):
    if not text:
        raise ValueError("text is empty")
    
    lines = text.splitlines()
    if not lines:
        raise ValueError("text is empty")
        
    result = []
    for line in lines:
        if line:
            result.append(line.split(','))
    
    if not result:
        raise ValueError("text is empty")
        
    return result