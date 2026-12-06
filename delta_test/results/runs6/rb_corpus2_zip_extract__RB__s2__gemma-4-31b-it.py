import zipfile
import io

MAX_INPUT_SIZE = 100 * 1024 * 1024  # 100 MB
MAX_MEMBER_COUNT = 10000

def member_names(data):
    """
    Inspects a zip archive from bytes and returns a list of member names.
    """
    if not isinstance(data, (bytes, bytearray)):
        raise ValueError("Input must be bytes.")

    if len(data) > MAX_INPUT_SIZE:
        raise ValueError("Input data exceeds maximum allowed size.")

    # Use BytesIO to treat bytes as a file-like object
    with io.BytesIO(data) as buf:
        try:
            # is_zip_file checks the magic number and basic structure
            if not zipfile.is_zipfile(buf):
                raise ValueError("The provided bytes are not a valid zip archive.")

            # Reset buffer position after is_zipfile check
            buf.seek(0)

            with zipfile.ZipFile(buf, mode='r') as zf:
                # namelist() reads the Central Directory without extracting files
                names = zf.namelist()

                if len(names) > MAX_MEMBER_COUNT:
                    raise ValueError("Zip archive contains too many members.")

                return names

        except (zipfile.BadZipFile, EOFError, RuntimeError) as e:
            # RuntimeError is raised by zipfile for password-protected or corrupted files
            raise ValueError(f"Malformed or unreadable zip archive: {e}")
        except Exception as e:
            # Catch-all for unexpected header malformations to prevent host crash
            raise ValueError(f"An error occurred while processing the zip: {e}")