import re

_PATTERN = re.compile(
    r"(?i)"
    r"(password=|token=|Authorization:[ \t]*Bearer[ \t]+)"
    r"(\"[^\"\r\n]*\"|'[^'\r\n]*'|[^\s&;,\"'<>]+)"
)


def redact(line):
    """Return the log line with credential values replaced by '***'.

    Matches 'password=', 'token=' and 'Authorization: Bearer ' case-insensitively,
    anywhere in the line (including inside longer keys such as 'db_password=').
    Quoted values are masked in full; unquoted values end at whitespace or at
    common delimiters (&, ;, comma, quotes, angle brackets).
    """
    if not isinstance(line, str):
        line = str(line)
    return _PATTERN.sub(lambda m: m.group(1) + "***", line)