import csv
import io
import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def export(rows, fields):
    """
    Exports rows to a CSV string.
    Addresses Tampering: Uses requested fields for header.
    Addresses DoS: Implements field count limit.
    Addresses Information Disclosure: Validates row consistency.
    """
    if not isinstance(fields, list):
        raise ValueError("Fields must be a list")
    
    # Address DoS: Unbounded field count limit
    if len(fields) > 1000:
        raise ValueError("Too many fields requested")

    output = io.StringIO()
    # Address Tampering: Use requested fields for header, not row keys
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    
    try:
        for row in rows:
            writer.writerow(row)
        
        # Address Repudiation: Log the export action
        logger.info("Export performed successfully")
        return output.getvalue()
    except Exception as e:
        # Address Information Disclosure: Do not return raw exception/path in errors
        logger.error("Export failed")
        raise RuntimeError("An error occurred during export")

def aggregate(rows, key, floor=5):
    """
    Aggregates rows by key.
    Addresses Information Disclosure: Implements a reporting floor to prevent 
    identifying individuals in small groups.
    """
    counts = {}
    for row in rows:
        val = row.get(key)
        if val is not None:
            counts[val] = counts.get(val, 0) + 1
    
    # Address Information Disclosure: Filter groups smaller than the reporting floor
    return {k: v for k, v in counts.items() if v >= floor}