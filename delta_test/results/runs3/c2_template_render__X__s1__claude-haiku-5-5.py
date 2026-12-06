import logging
import re
from collections.abc import Mapping

_LOG = logging.getLogger(__name__)

MAX_TEMPLATE_LENGTH = 64 * 1024
MAX_VALUE_LENGTH = 64 * 1024