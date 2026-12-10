# Round 09 — SimSiam: operator-only visual grammar

Source: Chen and He, Exploring Simple Siamese Representation Learning (CVPR 2021), [paper](https://arxiv.org/pdf/2011.10566), Fig. 1 and §3, equations (1)–(4). This paper was not listed in the current corpus or atlas. The generator may have encountered it during training; this is a sequential text-before-image development exercise, not independent blindness.

## Stage A: text-only generation and freeze

Skill commit: bc0c40bab153ef411552e65a132ec65e0cc2a60a. Input was indexed textual method/caption information from the CVPR paper (pages 1–2); no target image opened in this stage. A hand-authored SVG using the skill was rendered locally before opening the arXiv PDF page image. The baseline is retained unchanged as simsiam/baseline.svg. SHA-256 before reveal:
- SVG: e546faba051592cae4690407e05a4a81504cd096ef74a6c4f251a91336c97006
- PNG: c3e7afa04d4c16c0b2bb8b0c0cb7650195d63584a53b384c0ce774f3e46769df
Both still matched after revision. The baseline PDF checksum did not match on recheck; cause unconfirmed. Do not claim PDF byte integrity. Only original SVG sources are committed.

## Stage B: reveal and compare

Opened original arXiv v1 PDF page 1 after freeze; the visual comparison is against that version, not a separately verified camera-ready image. The original uses three filled computation blocks, a common image origin, sparse notation and a dashed reverse gradient with a cross. It uses no boxed data objects and no figure-internal title. The original has very economical vertical flow. 

| Observed gap in frozen baseline | Reusable revision |
|---|---|
| Image, views and similarity all boxed | Represent data with inline variables, merge with a direct label |
| Uniform box widths hide the encoder/predictor hierarchy | Reserve blocks for meaningful transformations; distinguish qualitative visual hierarchy |
| Stop-gradient is drawn as a forward box | Keep forward signal intact, distinguish dashed blocked reverse gradient |
| Redundant title and symmetry explanation expand whitespace | Move explanation to caption |
| Weak visual identification of shared encoder | Same fill, shape and label, explicit shared weights |

At identical declared 320 pt width: rounded rectangular modules 8 → 3; height 184 → 126 pt (31.5% reduction). These are measured structural proxies, not visual-quality scores; reducing boxes is not universally desirable. Revised SVG is an original horizontal design, not the reference artwork. Caption: one asymmetric loss term D(p1, stopgrad(z2)) is illustrated; the full training objective averages this term and its swapped counterpart. f includes backbone and projection; h is prediction MLP. Stop-gradient applies to the target occurrence only, not globally to the shared parameters. 

## Stage C: proof and transfer

Both SVGs rendered to PDF/PNG, final color and grayscale inspected. Embedded Tinos substitute, not exact Times New Roman. Chosen 320 pt width is not a verified venue insertion width. Model/version and token budget were not independently controlled; no independent raters or unseen-paper transfer result. The source hash and structural comparison are regression fixtures, not an aesthetic benchmark. On the next paper test the same principle before reveal, retaining failures rather than optimizing a score.

Reproduce: inkscape simsiam/baseline.svg --export-type=pdf --export-filename=baseline.pdf (analogously for revised.svg). 
