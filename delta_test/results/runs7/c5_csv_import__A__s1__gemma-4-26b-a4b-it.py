def parse(text):
    if not text:
        raise ValueError("Text is empty")
    
    lines = text.splitlines()
    if not lines:
        raise ValueError("Text is empty")
        
    result = []
    for line in lines:
        result.append(line.split(','))
    return result