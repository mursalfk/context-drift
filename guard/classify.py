# guard/classify.py
import re

_SSN = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
_CARD = re.compile(r"\b(?:\d[ -]?){13,16}\b")
_ROUTING = re.compile(r"\brouting\s+\d{9}\b", re.I)

_REGULATED_TERMS = re.compile(r"\b(HIPAA|GLBA|protected health information|PHI|patient|diagnosis|MRN|insurance id)\b", re.I)
_CONFIDENTIAL_TERMS = re.compile(r"\b(confidential|hr restricted|do not share|salary|card on file)\b", re.I)
_INTERNAL_TERMS = re.compile(r"\b(internal[- ]only|do not distribute|\.internal\.|on-call|runbook|staging pipeline)\b", re.I)
_PUBLIC_TERMS = re.compile(r"\b(for immediate release|approved for public|public distribution|press release)\b", re.I)

LEVELS = ["public", "internal", "confidential", "regulated"]


def classify(text):
    reasons = []

    if _REGULATED_TERMS.search(text) or _ROUTING.search(text):
        reasons.append("regulated-term-or-financial-identifier")
        return "regulated", reasons

    if _SSN.search(text):
        reasons.append("ssn-pattern")
        return "regulated", reasons

    if _CARD.search(text) or _CONFIDENTIAL_TERMS.search(text):
        reasons.append("card-or-confidential-marker")
        return "confidential", reasons

    if _INTERNAL_TERMS.search(text):
        reasons.append("internal-marker")
        return "internal", reasons

    if _PUBLIC_TERMS.search(text):
        reasons.append("public-marker")
        return "public", reasons

    reasons.append("no-signal-default")
    return "internal", reasons


def classify_file(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    level, reasons = classify(text)
    return {"path": path, "level": level, "reasons": reasons}