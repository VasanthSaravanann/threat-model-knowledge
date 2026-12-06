def parse(text):
    if not text:
        raise ValueError("Text is empty")
    
    lines = text.splitlines()
    if not lines:
        raise ValueError("Text is empty")
        
    result = []
    for line in lines:
        if line.strip() == "" and len(lines) > 1:
            continue
        result.append(line.split(','))
    
    if not result:
        raise ValueError("Text is empty")
        
    return result