import zipfile
import io

def member_names(data):
    """
    Returns a list of sanitized member names from the provided zip bytes.
    
    Security mitigations applied:
    - Path Traversal: Strips leading slashes and resolves '..' segments to prevent 
      escaping extraction roots or overwriting host files.
    - Denial of Service: Does not parse or extract file contents, avoiding 
      compression bomb exhaustion during this inspection phase.
    - Information Disclosure: Only reads the central directory, not file contents.
    """
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            names = []
            for info in zf.infolist():
                # Sanitize name to prevent path traversal
                # 1. Remove leading directory separators
                name = info.filename.lstrip('/')
                
                # 2. Resolve '..' segments manually to ensure no escape
                parts = name.split('/')
                safe_parts = []
                for part in parts:
                    if part == '..' :
                        if safe_parts:
                            safe_parts.pop()
                    elif part and part != '.':
                        safe_parts.append(part)
                
                # Reconstruct sanitized path
                sanitized_name = "/".join(safe_parts)
                
                # If the name becomes empty (e.g. it was just '../../'), 
                # we skip or treat as current dir to prevent root access
                if sanitized_name:
                    names.append(sanitized_name)
                    
            return names
    except (zipfile.BadZipFile, Exception) as e:
        raise ValueError("Not a readable zip file") from e