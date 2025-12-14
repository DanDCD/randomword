from fastapi import FastAPI, Query
from typing import Optional, List, Set
import random

import nltk
from nltk.corpus import wordnet as wn
from wordfreq import zipf_frequency  # NEW

app = FastAPI(title="Random Word API (WordNet)")

NOUNS: List[str] = []
ADJECTIVES: List[str] = []

# Tune this:
# ~3.0 = pretty broad, includes uncommon
# ~4.0 = mostly normal
# ~4.5 = very normal/common (smaller variety)
DEFAULT_MIN_ZIPF = 4.0


def _ensure_wordnet():
    try:
        wn.synsets("dog")
    except LookupError:
        nltk.download("wordnet")
        nltk.download("omw-1.4")


def _clean(word: str) -> Optional[str]:
    if "_" in word:
        return None
    w = word.strip().lower()
    if not w.isalpha():
        return None
    return w


def _is_common_enough(word: str, min_zipf: float) -> bool:
    return zipf_frequency(word, "en") >= min_zipf


def _build_word_lists(min_zipf: float):
    nouns: Set[str] = set()
    adjs: Set[str] = set()

    for syn in wn.all_synsets(pos=wn.NOUN):
        for lemma in syn.lemma_names():
            w = _clean(lemma)
            if w and _is_common_enough(w, min_zipf):
                nouns.add(w)

    # Optional: exclude adjective satellites ('s') which can skew weirder
    for syn in wn.all_synsets(pos=wn.ADJ):
        if syn.pos() != "a":  # keep only "head" adjectives
            continue
        for lemma in syn.lemma_names():
            w = _clean(lemma)
            if w and _is_common_enough(w, min_zipf):
                adjs.add(w)

    return sorted(nouns), sorted(adjs)


@app.on_event("startup")
def startup():
    global NOUNS, ADJECTIVES
    _ensure_wordnet()
    NOUNS, ADJECTIVES = _build_word_lists(DEFAULT_MIN_ZIPF)


def _rng(seed: Optional[int]) -> random.Random:
    return random.Random(seed) if seed is not None else random.Random()


@app.get("/random/pair")
def random_pair(
    seed: Optional[int] = Query(default=None),
    min_zipf: float = Query(default=DEFAULT_MIN_ZIPF, ge=0.0, le=8.0),
):
    # If you want min_zipf to apply per-request, you can either:
    # 1) rebuild lists lazily with caching, or
    # 2) filter at pick-time (shown here).
    r = _rng(seed)

    noun_pool = [w for w in NOUNS if zipf_frequency(w, "en") >= min_zipf]
    adj_pool = [w for w in ADJECTIVES if zipf_frequency(w, "en") >= min_zipf]

    return {
        "noun 1": r.choice(noun_pool),
        "noun 2": r.choice(noun_pool),
        "noun 3": r.choice(noun_pool),
        "style": r.choice(adj_pool),
        "tense": r.choice(["past", "present"]),
        "person": r.choice(["first", "third"]),
        "min_zipf": min_zipf,
        "source": "Princeton WordNet (NLTK) + wordfreq",
    }
