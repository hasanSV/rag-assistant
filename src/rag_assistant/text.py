"""Text helpers used before documents are split into chunks."""

import re

_WHITESPACE = re.compile(r"\s+")


def normalize_whitespace(text: str) -> str:
    """Collapse runs of whitespace (spaces, tabs, newlines) into single spaces."""
    return _WHITESPACE.sub(" ", text).strip()
