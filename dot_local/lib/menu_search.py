"""Deterministic name-first search shared by the native menu frontends."""
import re

def _normalize(value):
    return " ".join(str(value or "").casefold().split())

def _literal(text, query):
    if text == query:
        return (0, 0, len(text))
    if text.startswith(query):
        return (1, 0, len(text))
    if query in text:
        pos = text.index(query)
        return (2 if pos == 0 or not text[pos-1].isalnum() else 3, pos, len(text))
    tokens = query.split()
    if all(token in text for token in tokens):
        return (4, sum(text.index(token) for token in tokens), len(text))
    return None

def _fuzzy(text, query):
    gaps = 0
    for token in query.split():
        start = end = -1
        for ch in token:
            end = text.find(ch, end + 1)
            if end < 0:
                return None
            if start < 0:
                start = end
        gaps += end - start + 1 - len(token)
    return gaps

def ranked(items, query, name, metadata=lambda _: ""):
    """Literal name matches, then literal metadata; weak fuzzy only if none.
    Empty input preserves authored order. No concatenation across fields.
    """
    q = _normalize(query)
    rows = list(items)
    if not q:
        return rows
    literal, fuzzy = [], []
    for i, item in enumerate(rows):
        title, meta = _normalize(name(item)), _normalize(metadata(item))
        a, b = _literal(title, q), _literal(meta, q)
        if a is not None:
            literal.append(((0, *a, i), item))
        elif b is not None:
            literal.append(((1, *b, i), item))
        else:
            # Preserve abbreviation search, but never let it displace a
            # contiguous name/metadata match.
            score = _fuzzy(title, q)
            if score is not None:
                fuzzy.append(((score, len(title), i), item))
    return [item for _, item in sorted(literal or fuzzy, key=lambda x:x[0])]
