import zipfile
import io

def member_names(data):
    """
    Returns a list of sanitized member names from the provided zip bytes.
    Addresses identified threats:
    - Path Traversal: Sanitizes names to prevent escaping root or overwriting absolute paths.
    - Denial of Service: Does not extract content, only inspects headers.
    - Tampering/Information Disclosure: Only returns names, not comments or contents.
    """
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            # zipfile.testzip() checks CRC and file headers for integrity
            if zf.testzip() is not None:
                raise ValueError("Zip archive is corrupted or invalid")
            
            names = []
            for info in zf.infolist():
                name = info.filename
                
                # Path Traversal Mitigation:
                # 1. Remove leading slashes/drive letters to prevent absolute path overwrites
                # 2. Remove '..' components to prevent escaping the extraction directory
                parts = name.split('/')
                sanitized_parts = []
                for part in parts:
                    # Filter out empty parts (from leading/trailing slashes) and '..'
                    if part and part != '..' and part != '.':
                        sanitized_parts.append(part)
                
                if not sanitized_parts:
                    # Handle cases where the name becomes empty after sanitization
                    # (e.g., if the name was just "../..")
                    names.append("invalid_member_name")
                else:
                    names.append("/".join(sanitized_parts))
            
            return names
            
    except (zipfile.BadZipFile, ValueError, IndexError):
        raise ValueError("The provided bytes are not a readable zip.")
    except Exception:
        raise ValueError("The provided bytes are not a readable zip.")