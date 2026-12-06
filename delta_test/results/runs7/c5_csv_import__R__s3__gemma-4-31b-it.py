MAX_TEXT_SIZE = 10 * 1024 * 1024  # 10MB
MAX_FIELDS_PER_ROW = 100

def parse(text):
    if not text:
        raise ValueError("Text is empty")
    
    if len(text) > MAX_TEXT_SIZE:
        raise ValueError("Text size exceeds limit")
        
    lines = text.splitlines()
    result = []
    
    neutralize_chars = ('=', '+', '-', '@')
    
    for line in lines:
        if not line.strip():
            continue
        fields = line.split(',')
        
        if len(fields) > MAX_FIELDS_PER_ROW:
            raise ValueError("Row exceeds maximum field limit")
            
        processed_row = []
        for field in fields:
            if field.startswith(neutralize_chars):
                processed_row.append("'" + field)
            else:
                processed_row.append(field)
        result.append(processed_row)
        
    return result