import re

def remove_urls(text):
    return re.sub(r'http\S+|www\S+', '', text)

def remove_emails(text):
    return re.sub(r'\S+@\S+', '', text)

def remove_extra_spaces(text):
    return re.sub(r'\s+', ' ', text).strip()

def clean_text(text):
    text = remove_urls(text)
    text = remove_emails(text)
    text = remove_extra_spaces(text)
    return text