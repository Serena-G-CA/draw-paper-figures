# Scientific visual language

Based on Serena Guo's original study of 8 papers and 13 figures (7 December 2026). The study reports PDF-object color extraction, except QMIX's raster sampling. These are attributed observations, not independently re-extracted here. Our recommendations are a synthesis, not venue mandates.

## 1. Grammar before color

Write the single scientific claim, choose a topology from the [taxonomy](layout-taxonomy.md), inventory nodes, payloads, transformations, time and access permissions. Sketch in monochrome. Use neutral routine components and two to four chromatic families actually needed; status colors are local exceptions. Never assign a hue merely because a box is different.

Maintain a paper-wide registry: role ID, meaning, fill, stroke, text, glyph, edge encoding, figure IDs and evidence. Freeze it across teaser, method and appendix. If two independent attributes compete for hue, use labels, symbols or line styles for the second. As in AlphaFold 3, node fill can encode module type while edges encode payload. As in SAM and OpenVLA, tokens can inherit their provenance color. After a merge label the new object instead of arbitrarily choosing a source hue.

## 2. Original reusable palette

White canvas, shallow fill, related darker stroke, readable text. Avoid gradients, shadows, thick borders and decorative icons by default. For categorical fusion, labeled tracks and an explicit concatenate/add operator are clearer than an ambiguous gradient. Continuous gradients require a defined scale.

| Family | Fill | Stroke | Text | Text/fill | Stroke/fill |
|---|---|---|---|---:|---:|
| neutral | `#F7F7F5` | `#676D70` | `#25282B` | 13.82 | 4.90 |
| blue | `#E3ECF5` | `#496A8A` | `#29455E` | 8.34 | 4.74 |
| green | `#E3EDE5` | `#4A7458` | `#294D36` | 7.93 | 4.46 |
| amber | `#F8EBD7` | `#89652F` | `#5D431F` | 7.80 | 4.50 |
| purple | `#ECE5F1` | `#765C88` | `#4D3A60` | 8.16 | 4.66 |
| red | `#F5E4E2` | `#A05250` | `#703936` | 7.34 | 4.47 |
| teal | `#DDEDEC` | `#457575` | `#294E50` | 7.57 | 4.29 |

![Original palette](../assets/palette-guide.svg)

Contrast ratios use the WCAG sRGB relative luminance formula. Internal targets: 4.5:1 for label text, 3:1 for outlines against fill and white. These are not print standards or proof of color-vision accessibility. Inspect grayscale and protan/deutan simulations; use words, symbols or line treatment in addition to hue.

## 3. Paper-type profiles

Defaults for a new manuscript, not universal meanings. Select only necessary roles; do not silently change the mapping mid-paper.

| Profile | Suggested roles |
|---|---|
| architecture | backbone = neutral; input = blue; contribution = green; auxiliary = purple; output = amber |
| audit | backbone = neutral; development = blue; audit = purple; decision = amber; accept = green; withhold = red |
| control | backbone = neutral; observation = blue; prediction = purple; action = green; intervention = amber; violation = red |
| multimodal | backbone = neutral; vision = blue; language = green; action = purple; fusion = amber |
| agent | backbone = neutral; planning = purple; execution = blue; memory = amber; verified = green; failure = red |
| theory | backbone = neutral; assumptions = blue; proposed = green; boundary = amber; counterexample = red |
| teaser | backbone = neutral; highlight = blue |

## 4. Reference colors reported in the source study

| Source | Selected reported values (not our defaults) |
|---|---|
| MAE Fig. 1 | visible token #A5DCE0; mask #A7A9AC; output #EA7E73; network #D1D3D4 / #808285 |
| Diffusion Policy Figs. 1–2 | observation #D9D9D9; action #CAD2FF / #4F68FF; Fig. 1 action #A4C2F4 / #3C78D8 |
| SAM Figs. 1, 4, 14 | image encoder #D5E8D4 / #8EBB76; prompt #E1D5E7 / #C092D4; decoder #FCDCB4 / #F5A44B; data #DAE3F3 / #B4C7E7 |
| Voyager Figs. 2, 4 | curriculum #E0CEFB / #8D41FF; prompting #C2E1FC / #1B57CE; library #FEF7C4; verified #0A8F2E; failed #F94F62 |
| OpenVLA Figs. 1–2 | neutral #E6E6E6 / #929292; DINOv2 #FDF2CC / #F1C231; SigLIP #A4C2F4 / #4985E8; language #D9EAD3 / #6AA84F; action #DFCFF5 / #796891 |
| QMIX Fig. 2 | mixer #D9E7FC / #6C8DBE; agents #D4E7D3 / #81B166; hypernet #F8CDCB / #B65551 |
| AlphaFold 3 Fig. 2 | triangle update #FCE5CD; attention #F4CCCC; transition #D9EAD3; routine #F7F7F7 |
| DreamerV3 Fig. 1 | encoder #A8CAFF / #0053D6; decoder #E6D6FF / #A261FF; recurrent state #A6FFE0 / #14C8B9; value #FF7D45; action #F9526B; reward #FAD400 |

Values may vary across panels and versions. Matching preset colors does not establish which drawing software was used.

## 5. Typography and geometry

- Read actual manuscript insertion width; 240 pt single-column and 500 pt full-width are starting examples only. Effective font = source font × insertion width / source width. Aim for 8–10 pt after scaling; 5–9 pt observed in the study is descriptive, not a target.
- Prefer Times New Roman or Liberation Serif when consistent with the manuscript; use one sans family if the venue requires it. At most two or three sizes, italic variables, upright operators, dark readable text.
- Align shared modules and retain stable ports. Box size may signal qualitative prominence; quantitative size claims require a defined scale and evidence. Do not infer FLOPs or parameters from area.
- Start with 0.65–1 pt strokes and 4–8 pt interior padding at insertion size, then proof. Use orthogonal lines where they clarify routing; label every merge, condition, read/write and time boundary. Draw repeats once with a labeled count when equivalent. Actual tensor geometry requires known dimensions and axes.
- Real photographs, code and molecular glyphs can replace generic boxes if they genuinely communicate evidence. Label illustrative examples and avoid implying hardware or empirical validation not conducted.

## 6. Proof and delivery

Trace each edge against the manuscript; check phase/access boundaries and failure branches. Compare the role registry across figures. At final insertion size inspect text, clipping, crossing, arrowheads, grayscale and simulated color vision. Check vector output, fonts and searchable labels. Caption must explain special symbols and encodings; add a local legend when essential. Deliver editable source, vector render, caption, role registry and audit; state which checks did not run.

## Mandatory typography contract

All original diagrams request Times New Roman first. SVG fallbacks: Times, Liberation Serif, serif. Graphviz resolves the requested family via the host font system. CI uses available serif fallbacks; it does not certify exact embedded fonts. Install licensed Times New Roman locally and inspect `pdffonts figure.pdf` before claiming actual TNR. Do not redistribute proprietary fonts. Keep prose and operators upright, variables italic, bold limited to panel headings, and at most three type sizes. Target 8–10 pt at insertion (8 pt lint floor, not a universal venue rule). Run `python scripts/check_typography.py assets/horizon.svg --width-pt 240`; unsupported SVG geometry or CSS requires review. The source audit does not verify text overlap, clipping or actual font embedding.

The default Times New Roman contract is overridden by an explicitly selected venue profile when its documented typography differs (e.g. Nature). See [publication profiles](../docs/publication-quality.md). Do not present house palette choices as venue mandates.
