# PaperFig

**Scientific figures, built to be edited.**

[中文](README.zh-CN.md) · [Agent skill](SKILL.md) · [Reference atlas](docs/atlas.md) · [Documentation](docs/compiler.md)

![Evidence-to-vector workflow](assets/overview.svg)

An evidence-aware Agent Skill, vector compiler and local editor for research figures. Preserve scientific meaning from manuscript to editable artwork.

## Gallery

Original schematic examples; not experimental results or reproductions of published figures.

| Independent audit | Receding-horizon control |
| :---: | :---: |
| ![Independent audit](assets/audit.svg) | ![Receding horizon](assets/horizon.svg) |
| **Matched comparison** | **Training / inference** |
| ![Matched comparison](assets/comparison.svg) | ![Train and inference](assets/train-inference.svg) |
| **Asynchronous communication** | **Dual encoder** |
| ![Message age](assets/message-age.svg) | ![Dual encoder](assets/dual-encoder.svg) |

[All editable templates](assets/) · [Residual connection](assets/residual.svg) · [Module detail](assets/zoom.svg) · [Masked token reconstruction](benchmark/real_papers/)

## Quick start

**Agent Skill.** Clone the repository into your client's configured skills directory, keeping its relative paths. Ask the agent to use [SKILL.md](SKILL.md) with your manuscript and target insertion width.

**Command line.** Python 3.9+ and Graphviz are required for rendering. Inkscape enables Studio PDF/PNG export; Poppler supports font inspection and PDF extraction.

```sh
git clone https://github.com/Serena-G-CA/draw-paper-figures.git
cd draw-paper-figures
python -m pip install -e .
paperfig render examples/independent-audit.json --out build/audit
```

The compiler writes the original JSON specification, DOT, SVG, vector PDF, caption and audit. The optional Studio supports manuscript import, manual point-coordinate editing, node alignment, routing, local screenshot-reference overlays with opacity control and landmark measurements, and export. Optional model planning requires configured credentials and explicit consent to send manuscript text; no model or API key is needed for manual work.

| Task | Command / reference |
| --- | --- |
| Check scientific graph | `paperfig validate SPEC.json` |
| Audit node/edge quotations against manuscript text | `paperfig evidence SPEC.json MANUSCRIPT.pdf --strict` |
| Compare layout candidates | `paperfig render SPEC.json --out build/auto --layout auto --palette audit` |
| Enforce automated quality checks | `paperfig render SPEC.json --out build/proof --strict` |
| Inspect insertion-size typography | `paperfig lint assets/horizon.svg --width-pt 240` |
| Global text clearance (Inkscape + optional proof extra) | `paperfig proof FIGURE.svg --width-pt 240 --strict-clearance` |
| Measure rendered label bounds | `paperfig proof benchmark/real_papers/rounds/final-coverage-proof.svg --width-pt 540` |
| Find relevant figure structures | `paperfig atlas "forecasting time grid"` |
| Edit and export a project | [Studio guide](docs/studio.md) |

## Design system

[Composable figures](docs/composable-figures.md) · [LaTeX font checks](docs/latex-typography.md) · [Studio ruler](docs/studio.md)

[Scientific Art Direction](docs/art-direction.md) — claim-first composition, relation-specific glyphs, visual hierarchy, semantic restraint and matched-width critique. Optional advisory source screening: `python -m paperfig.art_direction FIGURE.svg`. No automated aesthetic score or guarantee.

![Scientific color library](assets/color-library.svg)

**[Live palette proof · download HTML](https://raw.githubusercontent.com/Serena-G-CA/draw-paper-figures/main/assets/palette-preview.html)** — save the file and open it locally in a browser. Click a role and a swatch to recolor the example or your own supported SVG instantly. No server or separate site. [Instructions](docs/color-library.md#live-palette-proof).

[Choose from 29 color families and HEX triples](docs/color-library.md) directly in the Skill. Example prompt: `input=sky, contribution=paper_ochre, output=mint`. No local web editor required. For the compiler use `--palette 'conference:input=sky,contribution=paper_ochre,output=mint'`.

Use color to encode roles, not decoration. Retain editable text, an explicit reading order, and consistent visual semantics across the manuscript. The publication typography gate requires actual Times New Roman with no fallback stack, and LaTeX math mode for every visible number and mathematical expression. Use the `PaperFigText` / `PaperFigMath` wrappers and run `python -m paperfig.latex_proof FIGURE.tex --out build/latex-proof --trusted` before claiming publication readiness. See the [hard LaTeX typography contract](docs/latex-typography.md).

[Design guide](docs/style-system.md) · [Publication profiles](docs/publication-quality.md)

**Editorial composition review:** `python -m paperfig.editorial SPEC.json --open-context PROCESS_ID --out build/editorial` produces a boxed baseline and three reflowed, selectively unboxed graph candidates with equal-width previews and a graph identity/proxy audit plus Inkscape-measured label-to-label overlap and near-contact diagnostics. Explicitly approve only nonsemantic process borders; retain the baseline and choose by rendered review, not an aesthetic score.

**Experimental vision redraw:** [image-guided layout loop](docs/vision-redraw.md) uses actual PNG previews, bounded model proposals, vector recompilation and quality gates. External vision requests require explicit consent; orientation is locked by default.

## Validation

The compiler rejects invalid endpoints, undocumented backward phase edges and prohibited transitive paths. Layout search compares up to twelve deterministic candidates using approximate geometry and typography checks. Inkscape proof checks rendered label bounds. Install `python -m pip install -e ".[proof]"` for global clearance, which uses Pillow and isolated Inkscape paint masks. With `render --clearance`, the graph compiler ranks candidate layouts using clearance findings and treats detected crowding/overlap as quality issues; missing measurement requires review. Native SVG labels inside shapes need explicit `data-label-for="container-id"`; Graphviz groups are recognized automatically. Default thresholds are 3 pt inner padding and 2 pt separation at actual insertion width. Complex referenced content, multi-run text and exhausted proof budgets are incomplete, not passes. These checks do not establish manuscript truth, collision-free artwork or venue compliance. Inspect the final figure at actual insertion size.

```sh
python -m unittest discover -s tests -v
python scripts/check.py
python scripts/run_layout_benchmark.py --out build/layout-benchmark
```

The [evaluation suite](benchmark/README.md) includes synthetic tasks, graph fixtures, real-paper development records and a sealed paired-review protocol. No independent visual-quality gain is claimed. For a bounded style-repair demonstration run `python -m paperfig.critic benchmark/critic_demo/design.json --out build/critic --preview`. See [CI](.github/workflows/check.yml) for the complete checks.

---

Created by Yifan Guo (Serena Guo). [MIT License](LICENSE) · [Citation](CITATION.cff) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)
