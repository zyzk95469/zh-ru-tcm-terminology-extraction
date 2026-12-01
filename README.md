# Chinese–Russian TCM Terminology Extraction

[中文说明](README_zh.md) · [Experiment details and limitations](docs/results.md)

Research code and a small demonstration for extracting Chinese–Russian traditional Chinese medicine terminology pairs from Russian-language documents. The research compares a PDF text-layer regex baseline with vision-language models that read page images. Extracted pairs must be checked against the source page: the task is to find an author's actual bilingual correspondence, not to invent a translation.

This initial release includes a portable wrapper around the five archived regex patterns, a portable implementation of the document-level evaluation key, and the archived Chinese Qwen vision prompt. It does **not** include an executable vision-model pipeline, the research PDFs, the 372-pair reference, raw predictions, or the paper. Results below are archived findings, not results reproduced from the synthetic example.

## Selected findings

On **25 test documents** with **372 reference pairs**, document-level F1 was **9.0%** for regex over the PDF text layer, **59.9%** for the Qwen vision configuration, and **46.5%** for DeepSeek vision with its V2 prompt. All three methods' candidate false positives were reviewed under common criteria by a single annotator. Model rankings changed with an earlier reference set. The methods use different inputs, and page correctness is not part of the automatic match. See [experiment details](docs/results.md) for counts, the OCR control, and limitations.

## Run the synthetic example

Python 3.10 or later is recommended. In a fresh virtual environment:

```bash
python -m pip install -r requirements.txt
python src/extract.py examples/synthetic.txt outputs/synthetic_predictions.jsonl
python src/evaluate.py --gold examples/synthetic_gold.jsonl --predictions outputs/synthetic_predictions.jsonl
```

The text and reference in `examples/` are invented solely for demonstrating the interface; they are not research samples. The extractor writes a new output file and refuses to overwrite one. To run again, choose a new output path or remove your own previous output. A `.pdf` input is read via PyMuPDF's text layer. The wrapper keeps the archived page-level patterns and document-level baseline deduplication, but its input/output interface differs from the original batch script.

The evaluator deduplicates by document name, exact Chinese string, and the first pymorphy3 lemma of each Russian Cyrillic word. It uses the same essential key as the archived evaluation; it does not filter a manifest, compute confidence intervals, or verify whether pairs exist on a page. Provide only documents in the intended evaluation set. It does not reproduce the reported paper results without the original frozen data and settings.

## Repository contents

- `src/historical_regex.py`: five archived regex patterns and page-level extraction logic.
- `src/extract.py`, `src/evaluate.py`: portable input/output wrappers and evaluation.
- `prompts/vision_qwen_zh.txt`: archived prompt only; no model or API calls are included.
- `examples/`: synthetic input and reference, unrelated to the original test corpus.
- `docs/results.md`: results, evaluation scope, provenance, and known limitations.

## Data and reuse

The research sources and annotations are withheld pending source-by-source permission and release decisions. Being able to access a document does not itself establish a right to redistribute it. No open-source licence is selected yet; contact the authors before reuse. Publication and citation details will be added after they are confirmed.
