import csv
import io
import logging

# Configuration for security controls
MIN_EXPORT_SIZE = 3
MIN_AGGREGATE_SIZE = 3
MAX_FIELDS = 100

logger = logging.getLogger(__name__)

def export(rows, fields):
    """
    Exports records to CSV.
    Addresses: 
    - Information disclosure: enforces minimum row count.
    - Tampering: uses requested fields for header, not row keys.
    - DoS: limits number of fields.
    - Repudiation: logs the export action.
    """
    if len(fields) > MAX_FIELDS:
        raise ValueError("Too many fields requested")
    
    if len(rows) < MIN_EXPORT_SIZE:
        raise PermissionError("Export size too small to maintain anonymity")

    logger.info(f"Exporting {len(rows)} records with fields {fields}")

    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()

def aggregate(rows, key):
    """
    Aggregates records by key.
    Addresses:
    - Information disclosure: suppresses groups below the reporting floor.
    """
    counts = {}
    for row in rows:
        val = row.get(key)
        if val is not None:
            counts[val] = counts.get(val, 0) + 1
    
    # Filter out groups smaller than the reporting floor
    return {k: v for k, v in counts.items() if v >= MIN_AGGREGATE_SIZE}

# Example usage / test
if __name__ == "__main__":
    RECORDS = [{"tenant":"a","region":"eu","amount":10} for _ in range(6)] + \
              [{"tenant":"b","region":"us","amount":5} for _ in range(2)]
    
    try:
        # This should succeed (6 'a's, 2 'b's = 8 total > 3)
        print("Export:\n", export(RECORDS, ["tenant", "region"]))
        # This should only show 'a' (6 >= 3), 'b' (2 < 3) is filtered
        print("Aggregate:", aggregate(RECORDS, "tenant"))
    except Exception as e:
        # Information disclosure: Generic error message, no paths returned
        print(f"An error occurred: {type(e).__name__}")