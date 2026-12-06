import logging
import re

logger = logging.getLogger(__name__)

MAX_TEMPLATE_LENGTH = 65536
_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")


def render(template, values):
    if not isinstance(template, str):
        raise TypeError("template must be a str")
    if len(template) > MAX_TEMPLATE_LENGTH:
        raise ValueError("template exceeds maximum length")

    rendered_names = []

    def _substitute(match):
        name = match.group(1)
        try:
            value = values[name]
        except KeyError:
            logger.warning("render failed: missing placeholder %r", name)
            raise KeyError(name) from None
        rendered_names.append(name)
        return str(value)

    result = _PLACEHOLDER.sub(_substitute, template)

    logger.info(
        "rendered template placeholders=%s output_length=%d",
        rendered_names,
        len(result),
    )
    return result