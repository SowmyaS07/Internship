
import re
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


def clean_text(text):

    # Step 1: Convert to lowercase
    text = text.lower()

    # Step 2: Remove punctuation and numbers
    words = re.findall(r"[a-z]+", text)

    # Step 3: Remove stop words
    words = [
        word for word in words
        if word not in ENGLISH_STOP_WORDS
    ]

    # Step 4: Return cleaned text
    return " ".join(words)
