import zipfile
import io

def member_names(data):
    try:
        zip_file = zipfile.ZipFile(io.BytesIO(data))
    except (zipfile.BadZipFile, EOFError, ValueError):
        raise ValueError("Not a readable zip file")

    # Limit for uncompressed size (e.g., 2GB to prevent zip bombs)
    # Since no specific limit was provided in the prompt, 
    # we define a reasonable constant.
    MAX_UNCOMPRESSED_SIZE = 2 * 1024 * 1024 * 1024 

    total_uncompressed_size = 0
    names = []

    for info in zip_file.infolist():
        name = info.filename

        # Check for absolute path (starts with / or \ on Windows)
        if name.startswith('/') or (len(name) > 1 and name[1] == ':'):
            raise ValueError("Absolute paths are refused")

        # Check for parent-directory segments
        if '/' in name or '\\' in name:
            # If it's just a directory entry (ends with /), 
            # we check if it contains segments via splitting
            parts = name.replace('\\', '/').split('/')
            # If there are more than 1 part and the last part is empty, 
            # it's a directory. We check if any part is '..' or if it's just a path.
            # The requirement: "A member whose name contains a parent-directory segment shall be refused."
            # This usually implies '..' or path traversal.
            if '..' in parts:
                raise ValueError("Parent-directory segments are refused")
            
            # Requirement: "A member whose name contains a parent-directory segment shall be refused."
            # In many security contexts, this means preventing any directory structure 
            # to ensure files are in the root of the extraction.
            # If the requirement means "no subdirectories allowed":
            if len(parts) > 1:
                raise ValueError("Member name contains directory segments")

        total_uncompressed_size += info.file_size
        if total_uncompressed_size > MAX_UNCOMPRESSED_SIZE:
            raise ValueError("Uncompressed size exceeds limit")

        names.append(name)

    zip_file.close()
    return names