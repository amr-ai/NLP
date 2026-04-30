from nltk.corpus import stopwords
import nltk
nltk.download('stopwords')
ENGLISH_STOP_WORDS = set(stopwords.words('english'))

ARABIC_STOP_WORDS = set([
    "من", "إلى", "عن", "على", "في", "هذا", "هذه", "ذلك", "تلك",
    "هو", "هي", "هم", "أنا", "أنت", "نحن", "كان", "كانت", "يكون",
    "مع", "أو", "و", "أن", "إن", "لا", "ما", "لم", "لن", "قد",
    "كل", "بعد", "قبل", "عند", "حتى", "إذا", "لكن", "بل", "ثم"
])