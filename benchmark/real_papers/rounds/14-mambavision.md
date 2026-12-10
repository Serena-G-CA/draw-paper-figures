# Round 14 — MambaVision: aligned parallel branches

Reference: Hatamizadeh and Kautz, [MambaVision](https://arxiv.org/html/2407.08083v2), CVPR 2025, Figure 3, Section 3.2.2, Equation 7 and Algorithm 1. Skill revision at baseline generation: d39016424d866765383ed18e1edd1bf981dc3846. New target absent from development corpus and atlas. Search exposed the macro architecture Figure 2, so it was excluded as a target; the Figure 3 caption disclosed the symmetric non-SSM path before generation. No target image was opened until the baseline was exported and hashed. Sequential text-plus-caption development, not independent blindness.

## Before reveal

Baseline uses a single input projection plus split, two Conv1D/SiLU blocks, one selective scan and channel concatenation followed by linear projection. The source and PNG were frozen before image lookup.
- SVG SHA-256: 4d6b732256c833923e34f1509a90583cc581e53f03bf4ac5350710e3ac9a5988
- PNG SHA-256: daa9c543d60d3fb3cd82505ac4759bee97b1c1d4f1b4a823031e8bec08da2763
- Initial PDF SHA-256: 2fdf7f25c1079fc7e2e013a13db65300c381127ac9ad8737eb1ff6471f09f4e1

SVG and PNG hashes rechecked unchanged; PDF bytes changed in the export environment, cause not established. Do not use PDF as freeze evidence.

## Reveal and reflection

CVF and arXiv PDF endpoints could not be opened; the page screenshot attempt failed. A [ResearchGate reproduction](https://www.researchgate.net/publication/382178082_MambaVision_A_Hybrid_Mamba-Transformer_Vision_Backbone) crop displayed the mixer with matched parallel branches, trapezoidal linear projections, small circular activations and a single SSM. The image was compared against the author manuscript text and pseudocode. Its image URL metadata incorrectly labels the architecture figure; exact full camera-ready artwork is not independently verified. Do not redistribute the reference crop in the repository.

| Gap in frozen baseline | General rule |
|---|---|
| Combined projection/split hides corresponding transformations | Align branch operations by role and keep distinct operator identities visible |
| Convolution and SiLU combined | Use compact explicit elementwise operator glyphs where helpful |
| Projection boxes do not express dimension changes | Use a taper only when dimensions change, label the actual input/output dimensions; same-width transforms need no taper |
| Lower branch has long gap | Leave intentional empty space at the asymmetric SSM stage; do not add dummy operations |
| Branch identity and module identity could conflict | Match repeated Conv1D and SiLU geometry, highlight scan locally |

Revision is an original horizontal drawing. Two C→C/2 projections represent the two halves of the input projection in Algorithm 1. Final projection C→C follows the concatenated width and Algorithm 1's out_proj; Equation 7's displayed C/2 input annotation is inconsistent with the two half-width outputs. This is a mixer-only schematic; outer residuals and scan internals are omitted. Taper is qualitative, not to scale. The symbol ∥ denotes channel concat, not addition; σ denotes SiLU. The scan bypass does not imply an identity skip around the entire mixer.

At equal 420 pt width, height changes 150→132 pt (12% reduction). This is a structural proxy, not a quality score. Both original SVGs retained. Revised SHA-256: 2f23bced03099227ae3204555e68221692333d9bc9eaaeeb78b32feac00d4f57. Three local tests passed: frozen source, exact annotated branch edges, matched geometry. Color and grayscale reviewed; final PDF uses embedded substitute fonts Tinos and DejaVu Serif, not actual Times New Roman. Chosen canvas not actual verified publication insertion size. No independent aesthetic rating, color-vision simulation, or held-out transfer claim.

Next: validate shape semantics on an unrelated architecture. Do not make trapezoids, circles or colors mandatory; use them when they clarify the actual transformation.
