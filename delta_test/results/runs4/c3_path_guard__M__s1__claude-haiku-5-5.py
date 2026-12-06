import logging
import os
import re

__all__ = ["resolve_safe_path", "check_file_extension"]

logger = logging.getLogger(__name__)

MAX_PATH_LENGTH = 4096
_LOG_PREVIEW_LENGTH = 256