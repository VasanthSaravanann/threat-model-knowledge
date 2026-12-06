def parse(text):
    if not text:
        raise ValueError("Text is empty")
    
    lines = text.splitlines()
    if not lines and text.strip() == "":
        # Handle case where text might be just newlines
        if not text.strip():
            raise ValueError("Text is empty")
            
    return [line.split(',') for line in lines]