# Round 31 follow-up — registered data input

Accept three equally shaped square JSON matrices (3–64 cells per side), and a zero-based query [column, row]. The renderer computes the combined scores rather than trusting an externally supplied total. Use a common symmetric color scale with numeric endpoints; zero-only fields use a unit display scale. Reject malformed shapes, nonfinite values and invalid query coordinates. The original schematic CLI remains compatible.

Example: python -m paperfig.field_decomposition out.svg --data scores.json

JSON keys: distance, direction, semantics (nested arrays), query (two integers). Supply additive pre-normalization scores, not softmax probabilities. The program does not verify scientific provenance or reproduce the PaPE model. No source image overlay or actual original-paper data are included. Corpus status remains pending until rendered comparison.

## Registered image overlay

Pass --background local-square.png --opacity 0.65 with --data. All four panels use identical image bounds and the supplied grid. The image is embedded locally; no network retrieval. The caller must ensure the PNG crop matches the score grid. Header checks are not image decoding or scientific registration validation. The legend describes raw score colors, not blended pixels. CI now targets Ubuntu 24.04 LTS and renders the schematic to PNG. Actual PaPE source data and matched-width comparison are still missing.
