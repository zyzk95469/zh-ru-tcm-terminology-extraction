"""Evaluate JSONL pairs using the P1 document-level matching key."""
import argparse
from functools import lru_cache
import json
from pathlib import Path
import re

import pymorphy3

morph = pymorphy3.MorphAnalyzer()


@lru_cache(maxsize=None)
def lemma(word):
    return morph.parse(word)[0].normal_form


def keys(path):
    result = set()
    with path.open(encoding="utf-8-sig") as file:
        for line_no, line in enumerate(file, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
                ru = " ".join(lemma(w) for w in re.findall(r"[а-яё]+", row["ru"].lower()))
                result.add((row["source_pdf"], row["zh"], ru))
            except (ValueError, KeyError, TypeError) as exc:
                raise ValueError(f"Invalid record at {path}:{line_no}: {exc}") from exc
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", type=Path, required=True)
    parser.add_argument("--predictions", type=Path, required=True)
    args = parser.parse_args()
    gold, pred = keys(args.gold), keys(args.predictions)
    tp = len(gold & pred)
    precision = tp / len(pred) if pred else 0.0
    recall = tp / len(gold) if gold else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    print(json.dumps({"reference": len(gold), "predicted": len(pred), "tp": tp,
                      "fp": len(pred - gold), "fn": len(gold - pred),
                      "precision": precision, "recall": recall, "f1": f1},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
