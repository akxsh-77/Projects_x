import re

def remove_urls(text):
    """Removes http/https links from text."""
    return re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)

def remove_emails(text):
    """Removes email addresses from text."""
    return re.sub(r'[\w\.-]+@[\w\.-]+', '', text)

def remove_special_characters(text):
    """Removes hashtags and special punctuation, keeping basic sentence structure."""
    return re.sub(r'[^a-zA-Z0-9\s.,!?]', '', text)

def clean_raw_text(text):
    """Orchestrates the cleaning steps."""
    text = remove_urls(text)
    text = remove_emails(text)
    text = remove_special_characters(text)
    return text