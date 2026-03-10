"""Utility functions for the Task Board application"""

from typing import Optional


def truncate_text(text: Optional[str], max_length: int = 50) -> Optional[str]:
    """Truncate text to a maximum length with ellipsis"""
    if not text:
        return text
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."
