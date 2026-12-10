# PaperFig

**A scientific figure toolkit for research manuscripts.**

[中文](README.zh-CN.md) · [Agent skill](SKILL.md) · [Reference atlas](references/atlas.md) · [Documentation](docs/compiler.md)

![Evidence-to-vector workflow](assets/overview.svg)

PaperFig pairs an evidence-aware Agent Skill with a local vector compiler and precision editor. Design the figure around the scientific claim, preserve information boundaries, and deliver editable artwork rather than a screenshot.

## Gallery

Original schematic examples; not experimental results or reproductions of published figures.

| Independent audit | Receding-horizon control |
| :---: | :---: |
| ![Independent audit](assets/audit.svg) | ![Receding horizon](assets/horizon.svg) |
| **Matched comparison** | **Training / inference** |
| ![Matched comparison](assets/comparison.svg) | ![Train and inference](assets/train-inference.svg) |
| **Asynchronous communication** | **Dual encoder** |
| ![Message age](assets/message-age.svg) | ![Dual encoder](assets/dual-encoder.svg) |

[All editable templates](assets/) · [Residual connection](assets/residual.svg) · [Module detail](assets/zoom.svg)

## Use

**Agent Skill.** Clone the repository into your client's configured skills directory, keeping its relative paths. Ask the agent to use [SKILL.md](SKILL.md) with your manuscript and target insertion width.

**Command line.** Python 3.9+ and Graphviz are required for rendering. Inkscape enables Studio PDF/PNG export; Poppler supports font inspection and PDF extraction.

```sh
git clone https://github.com/Serena-G-CA/draw-paper-figures.git
cd draw-paper-figures
python -m pip install -e .
paperfig render examples/independent-audit.json --out build/audit
paperfig studio
```

The compiler writes the original JSON specification, DOT, SVG, vector PDF, caption and audit. Studio supports manuscript import, manual point-coordinate editing, node alignment, routing, and export. Optional model planning requires configured credentials and explicit consent to send manuscript text; no model or API key is needed for manual work.

| Task | Command / reference |
| --- | --- |
| Check scientific graph | `paperfig validate SPEC.json` |
| Compare layout candidates | `paperfig render SPEC.json --out build/auto --layout auto --palette audit` |
| Inspect insertion-size typography | `paperfig lint assets/horizon.svg --width-pt 240` |
| Find relevant figure structures | `paperfig atlas "forecasting time grid"` |
| Edit and export a project | [Studio guide](docs/studio.md) |

## Design system

![Semantic color families](assets/palette-guide.svg)

Use color to encode roles, not decoration. Retain editable text, an explicit reading order, and consistent visual semantics across the manuscript. The default font is Times New Roman; choose the publication profile independently of the palette.

[Visual language](references/style-system.md) · [Layout taxonomy](references/layout-taxonomy.md) · [Publication profiles](docs/publication-quality.md) · [Print proof](references/print-proof.md)

## Validation

The compiler rejects invalid endpoints, undocumented backward phase edges and prohibited transitive paths. Layout search compares six deterministic candidates using approximate geometry and typography checks. These checks do not establish manuscript truth, collision-free artwork or venue compliance. Inspect the final figure at actual insertion size.

```sh
python -m unittest discover -s tests -v
python scripts/check_templates.py
python scripts/run_layout_benchmark.py --out build/layout-benchmark
```

The [evaluation suite](benchmark/README.md) uses synthetic tasks and graph fixtures; no model-comparison or aesthetic-performance claim is made. See [CI](.github/workflows/check.yml) for the complete checks.

---

Created by Yifan Guo (Serena Guo). [MIT License](LICENSE) · [Citation](CITATION.cff) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)
