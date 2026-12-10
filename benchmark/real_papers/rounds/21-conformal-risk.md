# Round 21 — Statistical evidence, not just process

[Conformal Risk Control, arXiv v4, Fig. 1, p. 6](https://arxiv.org/pdf/2208.02814v4#page=6). The abstract page was read first, then the [initial SVG was frozen](https://github.com/Serena-G-CA/draw-paper-figures/commit/5d826de1030f5777fbe3fb59f30d7f36d9db704b) before opening the PDF and screenshot-inspecting page 6. The figure target was selected after reveal; the pre-reveal source, not raster, was frozen. Prior model exposure is possible. This is an intentionally limited development comparison, not a controlled blind test.

| Baseline decision | Observed reference decision | Transfer |
|---|---|---|
| Generic calibration-to-prediction chain | Aligned real segmentation images and masks with error categories | Show the observable object and relevant errors rather than abstract nouns. |
| Guarantee as a text label | Distribution of FNR over repeated splits, target line | Separate theoretical expected risk from individual split risks. |
| No cost | Set-size distribution beside risk | Show the tradeoff and define the cost denominator. |

The original reports repeated random splits with both risk and set-size statistics. Our [revised specification](conformal-risk/revised.json) uses a clearly symbolic mask; the two empirical panels are marked missing because raw trial samples were not supplied. It does not reproduce patient imagery or invent histograms. Render with `python -m paperfig.panels benchmark/real_papers/rounds/conformal-risk/revised.json revised.svg`. No visual similarity score, independent rater or print proof.

## Generalization
Use evidence-labelled panels for statistics, mechanism/measurement contrasts and robotics examples. Composition shares a small matrix/graph/trajectory/set primitive library rather than creating a paper-specific renderer. The primitive library does not infer scientific relations, route between panels, measure text overflow or establish evidence truth.

Before visual revision, record the scientific claim and source, the reference-visible reading order, omissions, and the specific failure mechanism. Inspect both rendered outputs at identical insertion size and grayscale; do not infer quality from a source-only audit. Use the [review protocol](../../../docs/panel-composition.md) for future independent reviews.
