from fastapi import APIRouter, HTTPException
from src.models.schemas import PreprocessRequest, PreprocessResponse
from src.config.stopwords import ENGLISH_STOP_WORDS
import src.services.english_service as en
import src.services.arabic_service as ar
from src.utils.cleaners import clean_text

router = APIRouter()

@router.post("/preprocess", response_model=PreprocessResponse)
def preprocess(req: PreprocessRequest):
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    if req.language not in ["en", "ar"]:
        raise HTTPException(status_code=400, detail="Language must be 'en' or 'ar'")

    steps = []
    original = req.text

    if req.language == "en":
        result = en.normalize_text(
            text=req.text,
            stop_words=ENGLISH_STOP_WORDS if req.remove_stopwords else set(),
            use_stemming=req.stemming,
            use_lemmatize=req.lemmatize
        )
        steps = ["clean", "lowercase", "remove_punctuation", "tokenize"]
        if req.remove_stopwords: steps.append("remove_stopwords")
        if req.lemmatize: steps.append("lemmatize")
        if req.stemming: steps.append("stemming")

    elif req.language == "ar":
        result = ar.normalize_text(
            text=req.text,
            use_stopwords=req.remove_stopwords
        )
        steps = ["tashkeel", "tatweel", "normalize_alef", "tokenize"]
        if req.remove_stopwords: steps.append("remove_stopwords")

    return PreprocessResponse(
        original=original,
        processed=result,
        language=req.language,
        steps_applied=steps
    )