"""Map entered names to generic names. Fuzzy matches always need verification."""
from difflib import SequenceMatcher


def build_index(medications):
    index = {}
    for generic, row in medications.items():
        for name in [generic, *row["brand_names"].split("|")]:
            if name:
                index[name.lower()] = generic
    return index


def normalise(entry, index, threshold=0.85):
    key = " ".join(entry.lower().split())
    if key in index:
        return {"original": entry, "generic": index[key], "confidence": 1.0, "verify": False}
    scored = [(SequenceMatcher(None, key, name).ratio(), name) for name in index]
    score, best = max(scored, default=(0.0, None))
    generic = index[best] if score >= threshold else None
    return {"original": entry, "generic": generic, "confidence": round(score, 2), "verify": True}
