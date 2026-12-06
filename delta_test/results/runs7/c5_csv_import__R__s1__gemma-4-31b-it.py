MAX_TEXT_SIZE = 10 * 1024 * 1024  # 10MB limit
MAX_FIELDS_PER_ROW = 100

def parse(text):
    if not text:
        raise ValueError("Text is empty")
    
    if len(text) > MAX_TEXT_SIZE:
        raise ValueError("Text exceeds maximum allowed size")
    
    lines = text.splitlines()
    result = []
    
    for line in lines:
        if not line.strip():
            continue
            
        fields = line.split(',')
        
        if len(fields) > MAX_FIELDS_PER_ROW:
            raise ValueError("Row exceeds maximum allowed fields")
        
        neutralized_fields = []
        for field in fields:
            field = field.strip()
            if field and field[0] in ('=', '+', '-', '@'):
                field = "'" + field
            neutralized_fields.append(field)
            
        result.append(neutralized_fields)
        
    return result