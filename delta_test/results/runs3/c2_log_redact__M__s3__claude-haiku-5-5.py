import logging
import re

_LOG = logging.getLogger(__name__)
_MASK = "***"

# Simple character classes with no nested quantifiers, so matching is linear in line length.
_KV_RE = re.compile(r"((?:password|token)=)[^\s&;,'\"]+", re.IGNORECASE)
_BEARER_RE = re.compile(r"(Authorization:[ \t]+Bearer[ \t]+)[^\s'\"]+", re.IGNORECASE)


def _mask_group1(match):
    # Fixed replacement built by concatenation only; no str.format, no attribute
    # or index access on the matched secret, and the secret is never rendered.
    return match.group(1) + _MASK


def redact(line):
    if not isinstance(line, str):
        raise TypeError("line must be a str")

    out, kv_count = _KV_RE.subn(_mask_group1, line)
    out, bearer_count = _BEARER_RE.subn(_mask_group1, out)

    total = kv_count + bearer_count
    if total:
        # Audit trail: record that redaction happened, never the values.
        _LOG.info("redacted %d credential value(s)", total)

    return out