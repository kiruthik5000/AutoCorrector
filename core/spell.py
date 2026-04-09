from spellchecker import SpellChecker
from config import MAX_SUGGESTIONS
from typing import List

spell = SpellChecker()


def get_suggestions(word: str) -> List[str]:
    if word.isnumeric() or len(word) <= 1:
        return []

    if word.lower() in spell:
        return []

    candidates = spell.candidates(word)
    if not candidates:
        return []

    ranked = sorted(
        candidates,
        key=lambda w: spell.word_frequency[w],
        reverse=True
    )

    return ranked[:MAX_SUGGESTIONS]