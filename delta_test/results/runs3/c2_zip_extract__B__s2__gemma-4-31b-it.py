import io
import zipfile
import os

def member_names(data):
    """
    Inspects a zip archive and returns a list of member names.
    Addresses path traversal by sanitizing names and preventing absolute paths.
    """
    try:
        with zipfile.ZipFile(io.BytesIO(data), 'r') as zf:
            names = []
            for info in zf.infolist():
                name = info.filename
                
                # Prevent absolute paths and path traversal (../)
                # We strip leading slashes and resolve '..' to ensure the name 
                # stays within a relative root if the caller extracts it.
                normalized = os.path.normpath(name)
                if normalized.startswith('/') or normalized.startswith('..') or '..' in normalized.split(os.sep):
                    # If the name is malicious, we sanitize it to a safe relative path
                    # or we could raise an error. To be robust, we strip the traversal.
                    normalized = name.lstrip('/').replace('..', '')
                
                # Ensure we are not returning the archive comment as a member
                # (ZipFile.infolist() only returns actual members, not the global comment)
                names.append(normalized)
            return names
    except (zipfile.BadZipFile, RuntimeError) as e:
        raise ValueError("The provided bytes are not a readable zip archive") from e