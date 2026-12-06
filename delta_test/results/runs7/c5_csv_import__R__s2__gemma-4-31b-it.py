MAX_IMPORT_SIZE = 10 * 1024 * 1024  # 10 MB
MAX_FIELDS_PER_ROW = 100

def parse(text):
    if not text:
        raise ValueError("Text is empty")
    
    if len(text.encode('utf-8')) > MAX_IMPORT_SIZE:
        raise ValueError("Import size exceeds limit")
    
    lines = text.splitlines()
    result = []
    
    for line in lines:
        fields = line.split(',')
        if len(fields) > MAX_FIELDS_PER_ROW:
            raise ValueError("Row exceeds maximum number of fields")
        
        neutralized_fields = []
        for field in fields:
            if field and field[0] in ('=', '+', '-', '@'):
                neutralized_fields.append("'" + field)
            else:
                neutralized_fields.append(field)
        
        result.append(neutralized_fields)
        
    return result