"""Run the archived P1 regex patterns on one supplied PDF or text file."""
import argparse
import json
from pathlib import Path

from historical_regex import extract_pairs_from_text, normalize


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="One UTF-8 .txt or .pdf file")
    parser.add_argument("output", type=Path, help="New JSONL output file")
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output already exists; choose a new path.")

    if args.input.suffix.lower() == ".pdf":
        import fitz
        with fitz.open(args.input) as doc:
            pages = [page.get_text() for page in doc]
    elif args.input.suffix.lower() == ".txt":
        pages = [args.input.read_text(encoding="utf-8-sig")]
    else:
        parser.error("Input must be a .txt or .pdf file.")

    seen = set()
    rows = []
    for page_no, text in enumerate(pages, 1):
        for pair in extract_pairs_from_text(text):
            key = (args.input.name, pair["zh"], normalize(pair["ru"]))
            if key not in seen:
                seen.add(key)
                rows.append({"source_pdf": args.input.name, "page": page_no, **pair})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as out:
        for row in rows:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"Saved {len(rows)} unique pairs to {args.output}")


if __name__ == "__main__":
    main()
