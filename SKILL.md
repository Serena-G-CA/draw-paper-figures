---
name: draw-paper-figures
description: Design, redraw or critique editable research figures, method overviews, architectures, experimental protocols and 论文流程图 from manuscripts.
---

# Draw paper figures

## Workflow

1. **Extract meaning.** Read the method, equations and caption. For ordinary redraws inspect the existing figure; for reference-driven development do not open the target figure until the baseline has been frozen. State the single claim the reader must recover. Inventory inputs, operators, states and outputs; attach manuscript evidence to each node and edge. Record payload, direction, phase and forbidden information paths. Omit or flag unresolved claims; never invent results, timing or independence.
2. **Choose structure.** Apply the [scientific visual grammar](docs/visual-grammar.md) and inspect validation's advisory narrative_review (declared roles, repeated labels, isolated nodes and protected endpoints; never auto-delete): record the claim, foreground, context, omissions and phase boundaries before choosing geometry.  Select a topology by scientific question, using [layout taxonomy](docs/style-system.md#figure-taxonomy) and [figure atlas](docs/atlas.md). Sketch at the actual insertion width in monochrome. Align comparisons at their true divergence; separate environment time from solver iterations; show data availability, train-only signals and exclusion branches. Label merges and recurrence explicitly.
3. **Set visual language.** Read [style system](docs/style-system.md) and choose a consistent semantic palette. Use a neutral backbone, one contribution accent and additional accents only for distinct roles. Read the embedded [scientific color library](docs/color-library.md) and [registry](paperfig/palettes.json). Honor the user's chosen family IDs or explicit HEX triples for semantic roles. If none are specified, choose a suitable restrained preset and report the mapping. Do not require Studio or a server. Preserve geometry on color-only edits; check contrast and record exact colors across the manuscript. Pair color with labels, shapes or line styles. Use Times New Roman first unless the target publication requires otherwise; consult [publication profiles](docs/publication-quality.md). Never imply quantitative scale without evidence.
4. **Render and revise.** Produce editable SVG, DOT or TikZ and vector PDF when possible. Use native SVG/TikZ for time grids, mathematical typography or detailed insets. Route around unrelated nodes and shorten labels; split crowded panels instead of shrinking text. Match the manuscript's notation and keep all source text editable.
5. **Proof and deliver.** Follow [print proof](docs/style-system.md#print-proof): inspect at intended insertion size, grayscale and color-vision simulations; verify arrow semantics, clipping, glyphs, collisions and actual PDF fonts. Supply editable source, vector output, standalone caption and concise evidence/quality checklist. State any unavailable checks or unresolved facts. A successful render is not scientific or venue certification.

## Color library

![Scientific color library](assets/color-library.svg)

Choose any of the 29 families in a drawing request, e.g. `input=sky, contribution=paper_ochre, output=mint`. For compiled graphs pass `--palette 'conference:input=sky,contribution=paper_ochre,output=mint'`; for native SVG/TikZ use the registry's fill/stroke/text values directly. See [all HEX triples](docs/color-library.md).

For visual approval, use the repository's optional offline [palette proof](assets/palette-preview.html) (save/open the HTML locally); or show equivalent interactive swatches in the agent client if supported. Use the selected palette argument when rendering. For recoloring, preserve geometry and semantic roles; use role-tagged SVG groups or the matching graph spec. Do not require a website.

## Choose a starting point

| Scientific question | Editable template | Constraint |
| --- | --- | --- |
| When is an action executed? | [Time grid](assets/horizon.svg) | Set observation, action and replan indices from the manuscript. |
| What changes in an intervention? | [Matched comparison](assets/comparison.svg) | Share only genuinely shared operators and inputs. |
| Which evidence determines acceptance? | [Audit](assets/audit.dot) | Show audit access and any reuse accurately. |
| How stale is a received state? | [Event time](assets/message-age.svg) | Separate sampling, send, receipt and use; identify clock and units. |
| Which parts are frozen or expanded? | [Gallery](README.md#gallery) | Preserve ports, train/inference boundaries and residual operations. |

Use the atlas for design principles, not copied artwork. Label illustrative values as such. For aligned policy comparisons with mathematical insets, see [Round 04](benchmark/real_papers/rounds/04-policy-geometry.md) and run `python -m paperfig.policy_geometry OUTPUT.svg`. Derive example probability, energy and gradient geometry from a common analytic model where applicable; distinguish schematic direction from measured magnitude and learned scores.

## Executable paths

For graph-shaped figures, use the [v1 specification](docs/compiler.md), [schema](schema/figure-v1.schema.json) and [example](examples/independent-audit.json).

```sh
python -m paperfig validate SPEC.json
python -m paperfig render SPEC.json --out NEW_DIRECTORY --layout auto --palette architecture
python -m paperfig atlas "domain topology" --limit 5
```

Use fixed layout when direction is semantically meaningful; auto compares six alternatives. Inspect audit.json, including typography, geometry, candidate selection and PDF font inventory and quality gate. Use `--strict` for batch checks; non-clear results retain the bundle for revision. Correct forbidden paths in the scientific specification, never weaken constraints just to render.

For optional local manuscript-to-figure editing, see [Studio](docs/studio.md); ordinary skill usage does not require it. Author a spec with exact source quotations and import it, or run:

```sh
paperfig draft MANUSCRIPT --venue VENUE --width-pt WIDTH --spec SPEC --out draft.zip
```

Retain project.json and export from edited geometry. Model planning requires explicit consent to transmit text; it is disabled for the Nature profile. Check actual publisher policy. Exact quotation matching is not entailment.

Run `python scripts/check.py templates` after modifying shipped examples. Report actual validation and benchmark results only; see [evaluation protocol](benchmark/README.md).

## Specialized scientific figures

Choose the representation that expresses the claim, not a universal box diagram. Follow [visual grammar](docs/visual-grammar.md), [panel composition](docs/panel-composition.md) and [reference-driven recipes](docs/reference-driven.md) for executable examples and paper-specific constraints.

| Scientific object | Prefer |
| --- | --- |
| Token, tensor, feature identity | Aligned grids, shape labels, explicit provenance |
| Time, dynamics, robot pose | Matched coordinates, sampled states, explicit clocks and units |
| Sets, bounds, proofs | Actual constraints, strict boundaries, verified witnesses |
| Spatial assemblies | Sourced coordinates and shared camera; symbolic only if labelled |
| Experimental evidence | Real data, measured/computed distinction, uncertainty; mark missing |
| Multi-panel evidence | One focal claim, matched comparisons, declared reading order |

For whole manuscripts freeze the [semantic design contract](docs/publication-quality.md#whole-manuscript-semantic-design-contract). Keep categorical entity colors separate from quantitative scales.

## Critique and evaluation

Use graph layout search for bounded layout alternatives. For explicitly tagged simple SVGs, run the [visual critic](docs/publication-quality.md#bounded-visual-critic) to retain original and candidate, normalize only permitted declared style attributes, rerun audits and render equal-width previews. Inspect actual pixels and scientific meaning; never silently change labels, topology, evidence, axes or numerical data. Automated proxy improvements are not aesthetic proof.

For development freeze source and raster preview before revealing the exact reference where possible; retain failures, record exposure and compare scientific accuracy and visual grammar separately. Translate observations into reusable rules and tests. See the [development protocol](benchmark/real_papers/README.md) and [preserved recipes](docs/reference-driven.md). For independent validation use the [sealed paired-review protocol](benchmark/README.md#sealed-real-paper-evaluation); never tune on held-out cases, invent reviews or claim blind gains from known cases.
