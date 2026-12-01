"""The five historical patterns and page-level extraction logic, unchanged.

Adapted from the P1 archived baseline; file I/O is in extract.py.
"""
import re

CJK = r"[\u4e00-\u9fff\u3400-\u4dbf\uf900-\ufaff]+"


CYR = r"[А-Яа-яЁё\- ]+"


CYR_WORD = r"[А-Яа-яЁё]+"


def normalize(s: str) -> str:
    """Lowercase, strip punctuation, collapse whitespace, ё→е."""
    s = s.lower().replace("ё", "е")
    s = re.sub(r"[.,;:!?\"'«»()\[\]{}<>…–—\-]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


PAT1 = re.compile(
    rf"({CYR_WORD}(?:\s+{CYR_WORD}){{0,5}})\s*[\(\[]\s*({CJK})\s*[\)\]]"
)


PAT2 = re.compile(
    rf"({CJK})\s*[—–\-]\s*({CYR}(?:[^。！？\n]{{0,200}}))"
)


PAT3 = re.compile(
    rf"({CJK})\s*\[[^\]]+\]\s*'([^']+)'"
)


PAT4 = re.compile(
    rf"[«\"]([^»\"]+?)[»\"]\s*[\(\[]\s*({CJK})\s*[\)\]]"
)


PAT5 = re.compile(
    rf"({CJK})\s+({CYR_WORD}(?:\s+{CYR_WORD}){{0,3}})"
)


def extract_pairs_from_text(text: str) -> list[dict]:
    """Apply all regex patterns to a text block, return list of {zh, ru} pairs."""
    pairs = []
    seen = set()

    def add(zh: str, ru: str):
        zh = zh.strip()
        ru = ru.strip()
        if not zh or not ru:
            return
        if len(zh) < 1 or len(ru) < 2:
            return
        # Basic filter: ru must have Cyrillic, zh must have CJK
        if not re.search(r"[А-Яа-яЁё]", ru):
            return
        if not re.search(r"[\u4e00-\u9fff]", zh):
            return
        key = (zh, normalize(ru)[:30])
        if key not in seen:
            seen.add(key)
            pairs.append({"zh": zh, "ru": ru})

    # Pattern 1: Russian(cjk)
    for m in PAT1.finditer(text):
        ru, zh = m.group(1).strip(), m.group(2).strip()
        add(zh, ru)

    # Pattern 2: CJK — Russian
    for m in PAT2.finditer(text):
        zh, ru = m.group(1).strip(), m.group(2).strip()
        # Clean ru: stop at first sentence boundary or new CJK
        ru = re.split(r"[。！？\n]|(?=[\u4e00-\u9fff])", ru)[0].strip()
        add(zh, ru)

    # Pattern 3: CJK [pinyin] 'russian'
    for m in PAT3.finditer(text):
        zh, ru = m.group(1).strip(), m.group(2).strip()
        add(zh, ru)

    # Pattern 4: «Russian» (CJK)
    for m in PAT4.finditer(text):
        ru, zh = m.group(1).strip(), m.group(2).strip()
        add(zh, ru)

    # Pattern 5: CJK followed by Russian word
    for m in PAT5.finditer(text):
        zh, ru = m.group(1).strip(), m.group(2).strip()
        # Skip if ru is too short or looks like noise
        if len(ru.split()) <= 8:
            add(zh, ru)

    return pairs
