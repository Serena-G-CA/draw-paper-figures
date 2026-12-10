# Round 11 — SENet: tensor-to-vector geometry

Reference: Hu, Shen and Sun, [Squeeze-and-Excitation Networks](https://arxiv.org/abs/1709.01507), CVPR 2018; arXiv v2 Figure 1, page 2. Development exercise, not independent blindness; pretraining exposure cannot be excluded.

## Before reveal

Skill revision: aa1b5783be65a09f978f47ee1c7f91893292117a. FPN was rejected because search snippets exposed visual descriptions of figures. The replacement target SENet was absent from the existing corpus and atlas. Before drawing, read indexed CVPR method text, section 3.1–3.2, equations (1)–(4), without opening SENet Figure 1; an adjacent paper's textual SE comparison also appeared in search results, so do not claim fully isolated manuscript-only generation. No target figure image was opened until baseline SVG, PNG and PDF were generated and hashed. The baseline uses symbolic representations, GAP, two-layer excitation, sigmoid and channel scaling.

Freeze SHA-256:
- SVG: 49e0da9b1f2532475013f8b9938147867730423a66913e6567d119872c70688e
- PNG: eb7bce5fb907dccead6d28d0eb70cf16ccb41532594557e0de12a62ae6d01e82
- PDF (initial export): 41c8497c74b66a212591605446f79cd8acc5560d4eb52b506bcdee23496e5a14

SVG and PNG hashes matched after reveal. PDF byte hash changed; reason unverified, so exclude PDF as integrity evidence. Retained original baseline SVG is the primary reproducible artifact.

## Original reveal and reflection

Inspected arXiv v2 PDF page 2 after freeze. The CVF PDF opening endpoint was unavailable, so no independent camera-ready artwork comparison is claimed. Original Figure 1 uses dimensional feature-map volumes for X and U, thin channel vectors for spatial squeeze and excitation, then visibly differentiated output channel slices. It communicates the spatial-to-channel transformation directly, with operators labeled on arrows rather than in large boxes.

| Gap in baseline | Reusable rule |
|---|---|
| Tensor and descriptor both appear as letters | Use distinguishable rank-aware glyphs, with explicit dimension labels |
| GAP box hides shape transition | Place operator name along the transition from tensor to channel vector |
| Channel identity unavailable | Stable categorical fill, stroke and index for each matching channel |
| Excitation could be mistaken for elementwise independent processing | Show full-vector excitation formula; indices denote identity, not exclusive dependency |
| Scaling could imply concatenation or addition | Explicit multiplication and distinct feature/weight edges |

The revision uses indexed schematic channel slices for U, z, s and the reweighted output. The first transformation may change channel identity, so X is neutral. Excitation mixes channels; same-index color correspondence does not imply that a weight depends only on its matching descriptor. Color encodes identity rather than magnitude; no actual weights are fabricated. Equal-width slices illustrate a small representative channel count, not measured dimensions. Compared with the original, the revision adds explicit indices and an excitation equation, retains more explanatory text, and does not show quantitative variation in output channel intensities. No aesthetic superiority claim.

## Verification

Both drawings use 420 x 178 pt; that is a chosen comparison canvas, not verified venue insertion width. Revised default uses four illustrative channels, with 2–5 configurable. Four local unit tests passed (channel identity and color consistency, six flow-role annotations, deterministic output, seven invalid inputs); repository adds frozen-source hash test. Color and grayscale inspected at 160 dpi; adjusted a formula/edge collision after initial export. Vector PDF embeds Tinos rather than exact Times New Roman. No color-vision simulation or independent reviewer assessment this round. Tests verify declared schematic structure, not general scientific correctness or transfer.

Reproduce:
```sh
python -m paperfig.channel_geometry senet.svg --channels 4
python -m unittest discover -s tests -p test_channel_geometry.py -v
inkscape senet.svg --export-type=pdf --export-filename=senet.pdf
```

Next: evaluate the rank-aware glyph principle on a different manuscript before claiming generalization. Keep the paper selection and target reference reveal separate, and compare at actual insertion width.
