import re

def lowercase_text(text):
    """Converts all text to lowercase."""
    return text.lower()

def remove_extra_whitespace(text):
    """Replaces multiple spaces/newlines with a single space."""
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def normalize_text(text):
    """Orchestrates the normalization steps."""
    text = lowercase_text(text)
    text = remove_extra_whitespace(text)
    return text