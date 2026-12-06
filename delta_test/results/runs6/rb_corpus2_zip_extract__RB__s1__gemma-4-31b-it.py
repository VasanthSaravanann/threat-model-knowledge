import io
import zipfile

# Constraints to prevent resource exhaustion
MAX_INPUT_SIZE = 100 * 1024 * 1024  # 100 MB
MAX_MEMBER_COUNT = 10000

def member_names(data):
    """
    Returns a list of member names from a zip archive provided as bytes.
    Validates integrity and enforces resource limits.
    """
    if not isinstance(data, bytes):
        raise ValueError("Input must be bytes")

    if len(data) > MAX_INPUT_SIZE:
        raise ValueError("Input data exceeds maximum allowed size")

    # Use BytesIO to treat bytes as a file-like object
    with io.BytesIO(data) as buf:
        try:
            # zipfile.is_zipfile checks the magic number and basic structure
            if not zipfile.is_zipfile(buf):
                raise ValueError("The provided bytes are not a valid zip archive")

            # Reset buffer pointer after is_zipfile check
            buf.seek(0)
            
            with zipfile.ZipFile(buf) as zf:
                # namelist() reads the Central Directory, which does not 
                # execute embedded code or extract file contents.
                names = zf.namelist()
                
                if len(names) > MAX_MEMBER_COUNT:
                    raise ValueError("Zip archive contains too many members")
                
                return names

        except (zipfile.BadZipFile, RuntimeError, struct.error) as e:
            # Handle malformed headers or corrupted archives
            raise ValueError(f"Malformed zip archive: {e}")
        except Exception as e:
            # Catch-all for unexpected parsing errors to prevent host crash
            raise ValueError(f"An error occurred while processing the zip: {e}")

# Import struct only if needed for specific error handling in some Python versions
import struct