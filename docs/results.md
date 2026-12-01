# P1: experiment and interpretation

## Task and test set

Extract Chinese–Russian terminology pairs **actually present on a page** of Russian-language documents about traditional Chinese medicine (TCM). Both sides and their relationship need source-page verification. Model-supplied translations are not source evidence.

The manifest contains 30 entries; five `D_ocr_fail` entries were excluded, leaving **25 test documents**. The final reference set contains **372 pairs**. Candidate false positives from the regex baseline and both vision models were reviewed under the same criteria by one annotator; correct pairs could be added to the reference. The reference is therefore useful but remains dependent on the methods reviewed and the single annotator.

## Main results, final reference

Counts use unique `(document, Chinese string, Russian lemmas)` keys; pages do not enter the matching key. Precision, recall and F1 are derived from unrounded counts. These figures are reported from the archived experiment, not newly reproduced by this repository.

| Method | Predictions | True positives | Reference | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| PDF text layer + regex | 140 | 23 | 372 | 16.4% | 6.2% | 9.0% |
| Qwen vision model | 426 | 239 | 372 | 56.1% | 64.2% | 59.9% |
| DeepSeek vision model, V2 prompt | 166 | 125 | 372 | 75.3% | 33.6% | 46.5% |

In a later fixed-configuration control, the same 25 documents' 439 pages were rendered at 150 dpi, processed with Tesseract 5.5.0 (`rus+chi_sim`, PSM 3), then passed through the five historical rules. The resulting 229 unique predictions included 3 reference matches: F1 **1.0%**. Newly unique OCR candidates did not receive the same manual audit as the original three methods. This is one OCR configuration, not a comparison of all possible OCR systems.

## Limits and sensitivity

- With the initial 207-pair reference, Qwen and DeepSeek V2 had F1 **31.6% and 37.5%**; with the final 372-pair reference, they had **59.9% and 46.5%**. The ranking depends on reference construction.
- The DeepSeek V2 and V2n prompt sets differ by **11.7 percentage points** on the final reference; their instructions also differ in examples and wording, so the gap cannot be attributed to adjacency alone.
- Regex on the PDF text layer and a vision model reading images differ in more than model architecture. The OCR control does not separate all effects of input quality and model reasoning.
- The matching key does not include page number, so a correct pair assigned to the wrong page of the same document can match automatically. Source-page checking remains necessary.
- Independent expert annotation, a larger independent collection and evaluation with page-level references remain future work.

## Provenance

Figures derive from the P1 Chinese manuscript V8, the frozen final reference evaluation, and the 2026-11-26 P1 review recalculation (`review_v4/diagnostics.json` and `ocr_summary.json` in the private research archive). The later review corrects older claims about the prompt comparison and baseline extraction counts. The underlying documents, reference pairs and raw model predictions are not included in this release, so this repository does not by itself reproduce the research results.
