import re
import pyarabic.araby as araby
from src.config.stopwords import ARABIC_STOP_WORDS
from src.utils.cleaners import clean_text


def remove_tashkeel(text):
    return araby.strip_tashkeel(text)

def remove_tatweel(text):
    return araby.strip_tatweel(text)

def normalize_alef(text):
    return araby.normalize_alef(text)

def normalize_hamza(text):
    return araby.normalize_hamza(text)

def remove_punctuation(text):
    return re.sub(r'[^\w\s]', '', text)

def remove_stopwords(words):
    return [w for w in words if w not in ARABIC_STOP_WORDS]

def tokenize(text):
    return text.split()

def normalize_text(text, use_stopwords=True):
    text = clean_text(text)
    text = remove_tashkeel(text)
    text = remove_tatweel(text)
    text = normalize_alef(text)
    text = normalize_hamza(text)
    text = remove_punctuation(text)

    words = tokenize(text)

    if use_stopwords:
        words = remove_stopwords(words)

    return ' '.join(words)