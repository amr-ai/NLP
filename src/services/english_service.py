import re
import string
import html
import unicodedata
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer, PorterStemmer 


def remove_special_chars(text):
    re1 = re.compile(r'[ ]+')
    x = html.unescape(text)
    x = x.replace(' @.@ ', '.')
    x = x.replace(' @-@ ', '-')
    x = x.replace('\\', ' \\ ')
    return re1.sub(' ', x)


def remove_non_ascii(text):
    return unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode('utf-8', 'ignore')


def to_lowercase(text):
    return text.lower()


def remove_punctuation(text):
    translator = str.maketrans('', '', string.punctuation)
    return text.translate(translator)


def replace_numbers(text):
    return re.sub(r'\d+', '', text)


def remove_whitespaces(text):
    return text.strip()


def remove_stopwords(words, stop_words):
    return [word for word in words if word not in stop_words]


def stem_words(words):
    stemmer = PorterStemmer()  
    return [stemmer.stem(word) for word in words]


def lemmatize_words(words):
    lemmatizer = WordNetLemmatizer()
    return [lemmatizer.lemmatize(word, pos='v') for word in words]  

def text2words(text):
    return word_tokenize(text)


def normalize_text(text, stop_words, use_stemming=False, use_lemmatize=True): 
    text = remove_special_chars(text)
    text = remove_non_ascii(text)
    text = remove_punctuation(text)
    text = to_lowercase(text)
    text = replace_numbers(text)
    text = remove_whitespaces(text)
    words = text2words(text)
    words = remove_stopwords(words, stop_words)

    if use_stemming:
        words = stem_words(words)
    elif use_lemmatize:
        words = lemmatize_words(words)

    return ' '.join(words)  