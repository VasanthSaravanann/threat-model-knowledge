import csv
import io
import logging

# Configuration for security controls
MIN_EXPORT_SIZE = 5
MIN_AGGREGATE_SIZE = 5
MAX_FIELDS_COUNT = 100

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def export(rows, fields):
    """
    Exports records to CSV. 
    Addresses: 
    - Information disclosure: Enforces minimum row count to prevent individual isolation.
    - Tampering: Uses explicit fields for header.
    - DoS: Limits number of fields.
    - Repudiation: Logs export activity.
    """
    if not fields or len(fields) > MAX_FIELDS_COUNT:
        raise ValueError("Invalid or excessive field count")

    if len(rows) < MIN_EXPORT_SIZE:
        raise ValueError(f"Export size too small. Minimum {MIN_EXPORT_SIZE} rows required.")

    logger.info(f"Exporting {len(rows)} rows with fields: {fields}")

    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()

def aggregate(rows, key):
    """
    Aggregates records by key.
    Addresses:
    - Information disclosure: Suppresses groups smaller than the reporting floor.
    """
    counts = {}
    for row in rows:
        val = row.get(key)
        if val is not None:
            counts[val] = counts.get(val, 0) + 1
    
    # Filter out groups below the reporting floor to prevent identification
    return {k: v for k, v in counts.items() if v >= MIN_AGGREGATE_SIZE}

# Generic error wrapper to prevent path disclosure in exceptions
def safe_execute(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except Exception as e:
        # Log the actual error internally, return a generic message to the user
        logger.error(f"Operation failed: {str(e)}")
        raise RuntimeError("An internal error occurred. Please contact the administrator.")