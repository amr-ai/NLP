from pydantic import BaseModel
from typing import List, Optional

class PreprocessRequest(BaseModel):
    text: str
    language: str = "en"               # "en" or "ar"
    remove_stopwords: bool = True
    lemmatize: bool = True
    stemming: bool = False
    remove_punctuation: bool = True
    remove_numbers: bool = True

class PreprocessResponse(BaseModel):
    original: str
    processed: str
    language: str
    steps_applied: List[str]