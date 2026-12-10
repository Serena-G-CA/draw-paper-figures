# Round 01 — MAE Figure 1

Source: He et al., CVPR 2022, Fig. 1 and method (https://openaccess.thecvf.com/content/CVPR2022/papers/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.pdf). Reference inspected in the author's prior figure study, p. 2. Development only; not blinded.

Question: can the diagram communicate asymmetric masked encoding and positional restoration without relying on prose? Author-created graph-only DOT baseline (not a frozen previous skill run) compared with a specialized editable SVG rendered locally at a declared 480 pt width. The original is not redistributed.

| Observation | Fix | Evidence / limitation |
|---|---|---|
| Baseline uses labels for token lists | Compact visible-index strip, restored grid | Source encodes only selected identities; visual review |
| Equal box grammar hides asymmetry | Larger encoder, smaller decoder | Qualitative size, no compute ratio claimed |
| Mask positions are implicit | Dashed mask cells and original indices | Regression asserts exact stage identities |
| Source photo carries concrete content | Numbered schematic instead | Original still stronger in visual grounding; no real images fabricated |

Reference uses an image-patch example and a more compact visual treatment. Revised drawing retains more labels, represents positions rather than real pixel content, and is a two-column-width illustration, not a verified replacement at the original width. Rendered PNGs inspected; PDF uses embedded Tinos rather than actual Times New Roman. No numeric score or performance claim: no independent rater and no matched frozen model/skill runs.

Next: add patch texture with licensed/synthetic input; explicit selection glyph and separate mask injection; test on a different masked-modeling paper. Then tackle the receding-horizon time grid. Keep the 13 already-known references in development only.
