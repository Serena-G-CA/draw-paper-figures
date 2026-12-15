# Scientific visual language

Based on Serena Guo's original study of 8 papers and 13 figures (7 December 2026). The study reports PDF-object color extraction, except QMIX's raster sampling. These are attributed observations, not independently re-extracted here. Our recommendations are a synthesis, not venue mandates.

## 1. Grammar before color

Use the [scientific visual grammar plan](visual-grammar.md) to decide information selection, foreground, visual abstraction, asymmetric composition and semantic whitespace before drawing.

Write the single scientific claim, choose a topology from the [taxonomy](style-system.md#figure-taxonomy), inventory nodes, payloads, transformations, time and access permissions. Sketch in monochrome. Use neutral routine components and two to four chromatic families actually needed; status colors are local exceptions. Never assign a hue merely because a box is different.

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

### Conference preset: warm focal point, cool context

![Conference palette and role grammar](../assets/conference-palette.svg)

Use `--palette conference` or select `conference` in Studio for a restrained architecture diagram. The following original values are inspired by the role-based visual language described in the source study, particularly OpenVLA Fig. 2 ([paper](https://arxiv.org/html/2406.09246#S3)), not claimed as sampled colors or a conference requirement. The source paper's caption confirms the distinct visual-feature streams, projector and language backbone; this iteration does not independently extract the figure colors.

| Role | Fill | Stroke | Text | Text/fill | Stroke/fill |
|---|---|---|---|---:|---:|
| Input | `#DFEAF5` | `#416990` | `#213D58` | 9.20 | 4.72 |
| Contribution | `#F6E5CD` | `#976126` | `#553718` | 8.74 | 4.20 |
| Output | `#DDEDE7` | `#39766D` | `#214B43` | 8.06 | 4.35 |
| Storage | `#EAE4F2` | `#735B91` | `#443357` | 9.09 | 4.64 |
| Process / decision | Existing neutral | Existing neutral | Existing neutral | 13.82 | 4.90 |

The contribution is the focal accent, not every trainable component. Use neutral boxes for routine steps and a diamond for decisions; preserve output double borders and storage cylinders. A warm accent is not a warning by itself. Drop unused families; keep direct labels and line/shape encodings, and check grayscale and CVD at manuscript size. The contrast tests check local readability, not inter-family discrimination or actual print output. See [scientific color guidance](https://doi.org/10.1002/cpz1.1126).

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

All original diagrams request Times New Roman first. SVG fallbacks: Times, Liberation Serif, serif. Graphviz resolves the requested family via the host font system. CI uses available serif fallbacks; it does not certify exact embedded fonts. Install licensed Times New Roman locally and inspect `pdffonts figure.pdf` before claiming actual TNR. Do not redistribute proprietary fonts. Keep prose and operators upright, variables italic, bold limited to panel headings, and at most three type sizes. Target 8–10 pt at insertion (8 pt lint floor, not a universal venue rule). Run `python scripts/check.py typography assets/horizon.svg --width-pt 240`; unsupported SVG geometry or CSS requires review. The source audit does not verify text overlap, clipping or actual font embedding.

The default Times New Roman contract is overridden by an explicitly selected venue profile when its documented typography differs (e.g. Nature). See [publication profiles](publication-quality.md). Do not present house palette choices as venue mandates.

## Figure taxonomy

Choose topology by scientific claim, not venue. Domain and topology are orthogonal.

| Topology | Question | Construction | Reject if |
|---|---|---|---|
| Linear pipeline | What transforms into what? | One reading direction, labeled payloads | Undefined arrows |
| Matched comparison | What changed? | Align common backbone and first divergence | Unshared weights appear shared |
| Time-unrolled grid | When is data available? | Align observation, prediction, execution | Future leakage |
| Overview + inset | How does a module work? | Stable parent identity, matching ports | Inset changes interface |
| Closed loop | How does state evolve? | State, feedback payload, stop condition | Recurrence confused with bypass |
| Branching protocol | Who accepts or rejects? | Gate, predicates, separate exits | Missing branch |
| Phase-separated lanes | What is learned vs deployed? | Freeze marker, train/deploy boundary | Evaluation influences fit |
| Tensor geometry | What is indexed and combined? | Axes, token glyphs, explicit merge | Invented dimensions |
| Teaser + evidence | What is the contribution? | Concrete example, gray framing | Illustration presented as results |
| Mathematical geometry | Where does a guarantee hold? | Axes, sets, boundary assumptions | Schematic treated as measured |
| Evaluation lifecycle | What is a task and success? | Construction, split, frozen model, score | Changing counts or data leakage |
| Multi-panel narrative | How do mechanism and evidence connect? | Claim, mechanism, evidence where warranted | Contradictory panel order |

### Domain-specific recipes

**Architecture / multimodal:** neutral routine blocks; role-coded token strips. Keep conditioning signals at the receiving operation. For fusion show both tracks and name the operator. Use MAE, SAM, OpenVLA and CLIP.

**Forecasting / sequence:** horizontal time, vertical series axis. Distinguish past-only and future-known covariates from target labels; mark mask and forecast horizon. Use Chronos-2, TimeCMA and Mamba. Grouping does not permit future target access.

**Robotics / RL / control:** observed/planned/executed bands and current time marker; separate solver iterations from environment time. Align intervention and baseline at first true difference; separate decentralized observation from centralized training. Use Diffusion Policy, QMIX and DreamerV3.

**Agent / evaluation:** separate planner, tool interface, environment and storage; label actions, feedback and memory read/write. Separate benchmark construction from scoring. A passing test is not proof of correctness. Use Voyager, SWE-agent, SWE-bench, OSWorld.

**Statistics / theory:** separate candidate construction, freeze, calibration/test, decision. State independence/exchangeability as applicable. Label axes, feasible-set boundaries and precise guarantee; never imply every accepted candidate is correct. PRISMA provides screening topology, not statistical proof. See the atlas reading queue.

**Scientific AI:** use labeled shape glyphs when dimensions are known; distinguish latent representations from measurements; mark stop-gradient locally and shared weights only if supported. Use AlphaFold 2/3 and CombFold.

See [palette profiles](../paperfig/palettes.json) and the visual language above. Copy role_id, meaning, fill, stroke, text, glyph, edge encoding, figure IDs and evidence to a manuscript registry before designing any panel.

## Print proof

1. Read the actual insertion width from the manuscript class or layout. Several shipped SVG templates are 240 pt wide. A label drawn at 8 pt and inserted at 210 pt width prints at 7 pt (8 × 210 / 240). Increase labels or split panels if that impairs legibility.
2. Export with Inkscape and inspect the PDF page dimensions and text layer. Run from the repository root:

   ```sh
   inkscape assets/horizon.svg --export-type=pdf --export-filename=horizon.pdf
   pdfinfo horizon.pdf
   pdftotext -layout horizon.pdf -
   pdftoppm -singlefile -gray -scale-to 900 -png horizon.pdf horizon-gray
   ```

3. Inspect the grayscale proof and the final manuscript page. At each fork, read the two destinations aloud. Follow dashed edges and confirm their meaning is defined. Check arrows terminate at the intended box. Check subscripts and minus signs, including in PDF text extraction. A legible text layer alone cannot detect collisions.
4. For a revision, compare old and new against the same list of inputs, branches and outputs. Record intentional scientific changes separately from moved labels. If the manuscript leaves a quantity unknown, use its named symbol or omit the dimension.

Run the typography lint at actual insertion width; inspect `pdffonts figure.pdf` for font names and embedding. A source declaration is not proof of actual font use.

## Topology and matched-state refinements

Use scientific objects (nodes, edges, tensor glyphs, operators) before defaulting to boxes. Match network shapes for identical architectures; annotate differences in parameter state and updates locally. For graph attention, retain neighborhood identities and self-loops. Overlay multiple heads only when edge patterns remain legible at insertion width; otherwise use aligned small multiples with the same node coordinates and distinguish heads by line style and label. Use hue as redundant encoding, not an ungrounded weight scale. Distinguish concatenation from averaging and preserve activation order. See the [DINO](../benchmark/real_papers/rounds/12-dino.md) and [GAT](../benchmark/real_papers/rounds/13-gat.md) comparisons.

## Parallel branch geometry

Align repeated operations across branches, not just endpoints. Reserve a blank stage for a real bypass rather than inventing a dummy operation. Use matched glyph geometry for matching operation types and highlight only the asymmetric contribution. Compact elementwise activation symbols are useful when their meaning is defined. Taper a projection only if the source supports a dimension change; label dimensions explicitly and treat glyph proportions as schematic. See the [MambaVision comparison](../benchmark/real_papers/rounds/14-mambavision.md).

## Cross-figure and release checks

Preserve shared identities across overview and detail. Separate central training access from deployed input; mark source and tensor axes before fusion; distinguish observed and imagined time; use genuine evidence only when provided. Factor repeated operators into groups without deleting meaningful residuals or dependencies. See [final development coverage](../benchmark/real_papers/rounds/final-coverage.md). The guide is not independent evidence of aesthetic performance.
