import csv
import io
import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def export(rows, fields):
    """
    Exports rows to a CSV string.
    Addresses:
    - Information disclosure: Enforces a minimum row count (floor) to prevent individual isolation.
    - Tampering: Uses requested fields for header and row selection.
    - Denial of service: Limits field count.
    - Information disclosure: Generic error messages.
    """
    MIN_EXPORT_THRESHOLD = 3
    MAX_FIELDS = 100

    try:
        if len(fields) > MAX_FIELDS:
            raise ValueError("Too many fields requested")

        if len(rows) < MIN_EXPORT_THRESHOLD:
            logger.warning("Export attempted with insufficient rows")
            return ""

        output = io.StringIO()
        # Use requested fields as the source of truth for header/structure
        writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)
        
        logger.info(f"Exported {len(rows)} rows with {len(fields)} fields")
        return output.getvalue()

    except Exception as e:
        # Address Information disclosure: Do not return path or specific error details to user
        logger.error(f"Export failed: {type(e).__name__}")
        raise RuntimeError("An error occurred during export")

def aggregate(rows, key):
    """
    Aggregates counts by key.
    Addresses:
    - Information disclosure: Implements a reporting floor to prevent small group identification.
    """
    MIN_GROUP_THRESHOLD = 2
    counts = {}
    
    for row in rows:
        val = row.get(key)
        if val is not None:
            counts[val] = counts.get(val, 0) + 1

    # Filter out groups that fall below the reporting floor
    filtered_counts = {k: v for k, v in counts.items() if v >= MIN_GROUP_THRESHOLD}
    
    logger.info(f"Aggregation completed for key: {key}")
    return filtered_counts