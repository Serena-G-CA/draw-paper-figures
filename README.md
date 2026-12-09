# Draw Paper Figures

**Scientifically faithful, editable figures from research manuscripts.**

[中文文档](README.zh-CN.md) · [Agent Skill](SKILL.md) · [Figure atlas](references/atlas.md) · [Evaluation suite](benchmark/README.md)

![Workflow: evidence, semantic graph, layout, proof, source](assets/overview.svg)

An open-source Agent Skill for researchers preparing method overviews, model architectures, experimental protocols and control diagrams. The objective is not merely an attractive illustration: every arrow, information boundary and decision must agree with the manuscript.

## Quick start

Clone the repository and place the entire directory in your Agent Skills client's configured skills folder. Keep relative paths intact. Alternatively, provide the assistant with [SKILL.md](SKILL.md) and the relevant references and assets. Installation paths vary by client; this repository does not ship a standalone AI model.

```bash
git clone https://github.com/Serena-G-CA/draw-paper-figures.git
cd draw-paper-figures
```

Try this request:

> Use draw-paper-figures to create a single-column Figure 1. Development data selects a candidate rule; independent audit data is used only to test the frozen rule. Accept if the test passes; otherwise withhold. Return editable source, vector PDF, caption and evidence-to-arrow checklist.

## Scientific Figure Compiler

The repository now includes a lightweight Python CLI that validates an explicit figure specification, compiles deterministic DOT, and exports editable SVG and PDF with a machine-readable audit report. No API key or Python runtime dependencies are required; rendering requires Graphviz.

```bash
python -m pip install -e .
paperfig validate examples/independent-audit.json
paperfig render examples/independent-audit.json --out build/audit
```

The output bundle includes `spec.json`, `figure.dot`, `figure.svg`, `figure.pdf`, `caption.txt` and `audit.json`. The validator rejects unknown endpoints, missing evidence, invalid phase direction and forbidden transitive information paths. It estimates effective text size at the intended insertion width and flags small labels. Graphviz provides automatic layout; manuscript accuracy and visual proofreading still require human review.

[Specification and CLI reference](docs/compiler.md) · [JSON Schema](schema/figure-v1.schema.json) · [Examples](examples/) · [Compiler tests](tests/)

## Gallery

All templates below are original schematic examples, not empirical results or reproductions of published artwork.

| Independent audit | Matched method comparison |
| :---: | :---: |
| ![Audit](assets/audit.svg) | ![Comparison](assets/comparison.svg) |
| [DOT source](assets/audit.dot) | [SVG source](assets/comparison.svg) |
| **Receding horizon** | **Asynchronous communication** |
| ![Horizon](assets/horizon.svg) | ![Message age](assets/message-age.svg) |
| [SVG source](assets/horizon.svg) | [SVG source](assets/message-age.svg) |
| **Train / inference boundary** | **Dual encoder** |
| ![Train inference](assets/train-inference.svg) | ![Dual encoder](assets/dual-encoder.svg) |
| [SVG source](assets/train-inference.svg) | [SVG source](assets/dual-encoder.svg) |
| **Residual connection** | **Parent / detail view** |
| ![Residual](assets/residual.svg) | ![Zoom](assets/zoom.svg) |
| [SVG source](assets/residual.svg) | [SVG source](assets/zoom.svg) |

## Publication design system

![Scientific role palette](assets/palette-guide.svg)

Choose a manuscript-specific role registry, not a decorative theme. The [visual language](references/style-system.md) documents seven original contrast-checked color families, seven paper profiles, attributed source hex values, typography and proof rules. The [layout taxonomy](references/layout-taxonomy.md) classifies 12 structures by scientific question. The [atlas](references/atlas.md) indexes cases by domain and topology; new cases use figure captions and methods, not newly extracted source colors.

## Why this skill?

- **Evidence before aesthetics:** map objects, edges and phase boundaries to manuscript claims.
- **Layout follows scientific meaning:** choose time grids, matched comparisons, branching protocols or nested detail views.
- **Editable by default:** SVG, Graphviz DOT or TikZ; deliver a vector render and a self-contained caption.
- **Publication-scale proof:** verify effective type size, grayscale readability, glyphs and clipping.
- **No invented evidence:** distinguish illustrative values from measured results.

The [atlas](references/atlas.md) indexes 24 papers and 30 figure references, with guidance on when each visual convention can mislead. See [style and semantics](references/style-system.md) for the design rules.

## Reproducibility

Requirements: Python 3.9+, Graphviz, Inkscape and Poppler. On macOS the command-line executables must be on PATH; on Ubuntu install graphviz, inkscape and poppler-utils.

```bash
python3 scripts/check_templates.py
python3 scripts/check_benchmark.py
python3 scripts/check_palettes.py
python3 scripts/check_typography.py
python3 -m unittest discover -s tests -v
dot -Tpdf assets/audit.dot -o audit.pdf
inkscape assets/train-inference.svg --export-type=pdf --export-filename=train-inference.pdf
```

Template checks cover required labels, SVG/PDF page dimensions, and audit DOT/SVG semantic consistency. They do not prove the absence of collisions or scientific errors. Always follow the [print proof](references/print-proof.md).

## Evaluation

The [starter benchmark](benchmark/README.md) defines synthetic tasks with expected relationships and forbidden claims. It is a protocol and task set, **not a reported model comparison**. No performance gains are claimed.

## Contribute and cite

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CITATION.cff](CITATION.cff). Created by Yifan Guo (Serena Guo). Original code, templates and guidance are MIT-licensed; linked papers retain their own rights.

Original figures request Times New Roman first; see [typography contract](references/style-system.md#mandatory-typography-contract). Verify actual embedded fonts separately.

## Publication-aware rendering (0.3.0)

Select a publication profile and semantic palette independently; Times New Roman remains the default. Nature's standard-label profile explicitly uses Arial and a 5–7 pt range. The ML/IEEE profiles use advisory defaults. The render audit includes estimated Graphviz label overlap/clipping and a Poppler font inventory if available. Run `paperfig lint assets/horizon.svg --width-pt 240` for source typography checks. See [publication quality and limitations](docs/publication-quality.md). No profile certifies venue compliance.

## Layout selection and searchable atlas (0.4.0)

```bash
paperfig render examples/independent-audit.json --out build/auto --layout auto --palette audit
paperfig atlas "forecasting time grid" --limit 5
```

Opt-in layout search compares six candidates while retaining the scientific specification. All scores and failures are recorded in audit.json. The installed package includes a structured index of the existing 24 paper cases. See [the audit policy](docs/publication-quality.md#multi-candidate-layout-v04). These checks are conservative estimates and not measured gains in aesthetic quality.

## Reproducible layout stress test (0.5.2)

Run `python3 scripts/run_layout_benchmark.py --out build/layout-benchmark` to compare fixed and automatic layouts on five synthetic graph fixtures, retaining SVG/PDF, all audits and paired metrics. No API key is needed. See [benchmark protocol](benchmark/README.md); this is not a measured aesthetic or AI-model comparison.

## Geometry-aware routing (0.5.1)

Automatic layout now ranks approximate transverse edge crossings after label and typography defects. Studio reset routes try bounded orthogonal obstacle detours without overwriting manual bends. Audits flag crossing pairs and retain explicit partial/failure states. These are geometry proxies, not proof of visual quality. See [publication quality](docs/publication-quality.md) and [routing regression tests](tests/test_routing.py).

## PaperFig Studio (0.5 preview)

From manuscript text/PDF/DOCX/LaTeX to an evidence-anchored editable figure: launch `paperfig studio`, try the synthetic demo, choose the venue and insertion size, import a v1 spec or explicitly authorize a configured model, refine nodes and arrows in points, and export vector SVG/PDF and high-resolution PNG with an audit. See [Studio documentation](docs/studio.md). Nature AI planning is disabled pending author-policy review. Model planning requires separately configured credentials; manual mode and demo are local and free. PDF/PNG require Inkscape. This is an author-supervised preview, not a venue-compliance certification.

## Precision editing polish (0.5.3)

Reference-based node alignment and size matching, fit-width preview, keyboard undo/redo, automatic edge-label placement, label/node collision warnings and consistent storage symbols. Manual coordinates and semantic constraints remain authoritative. See [Studio documentation](docs/studio.md).
