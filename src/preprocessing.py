"""Shared text preprocessing - every team member must import it from here."""
import re
from functools import lru_cache

import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download("stopwords", quiet=True)

# Negation words change the sentiment ("not good"), so we never remove them
NEGATIONS = {"no", "not", "nor", "never"}
STOPWORDS = set(stopwords.words("english")) - NEGATIONS

stemmer = PorterStemmer()


@lru_cache(maxsize=None)          # remember stemmed words, much faster
def stem_word(word):
    return stemmer.stem(word)


def clean_text(text):
    """Light cleaning: keeps stop words and full word forms."""
    text = str(text).lower().replace("\u2019", "'")
    text = re.sub(r"<[^>]+>", " ", text)                  # HTML tags like <br />
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)    # URLs

    # Emoticons carry sentiment, so turn them into words
    text = re.sub(r":-?\)+|=\)+|:d\b", " smile ", text)
    text = re.sub(r":-?\(+|=\(+", " sad ", text)

    # Expand negative contractions: don't -> do not
    text = re.sub(r"\bwon'?t\b", "will not", text)
    text = re.sub(r"\bcan'?t\b|\bcannot\b", "can not", text)
    text = re.sub(r"n't\b", " not", text)
    text = re.sub(r"\b(do|does|did|is|was|are|were|would|could|should)nt\b", r"\1 not", text)
    text = re.sub(r"'(s|re|ve|ll|d|m)\b", " ", text)      # other contraction endings

    text = re.sub(r"[^a-z\s]", " ", text)                 # punctuation and numbers
    return re.sub(r"\s+", " ", text).strip()


def preprocess(text, remove_stopwords=True, stem=True):
    """Full pipeline. Switch the flags off for the preprocessing study."""
    tokens = clean_text(text).split()
    if remove_stopwords:
        tokens = [t for t in tokens if t not in STOPWORDS]
    if stem:
        tokens = [stem_word(t) for t in tokens]
    return " ".join(tokens)
