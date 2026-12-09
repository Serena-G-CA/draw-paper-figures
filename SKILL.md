---
name: draw-paper-figures
description: Design, redraw, or critique editable paper figures from a manuscript, including Figure 1, method overviews, model architectures, experimental protocols, and 论文流程图. Use when a researcher needs a figure, caption, or publication-scale layout.
---

# Draw paper figures

1. Read the relevant method, equations, caption and existing figure together. Write the one sentence a reader must recover. Inventory inputs, transformations, intermediate objects, outputs and their manuscript locations. For each arrow specify what travels, in which direction and during which phase. Omit unsupported connections. If a missing fact changes the scientific claim, flag it explicitly.
2. Choose geometry by the question the reader must answer. Consult [the figure atlas](references/atlas.md). For a comparison, keep the shared backbone and align the point of divergence. For repeated control, separate measured time from internal iteration. For an audit, draw data availability before decisions and expose exclusion branches. For a zoom, identify the parent module and preserve its input/output ports.
3. Sketch in monochrome at the intended column width. Establish one reading direction. Route conditions into the side of the operator they affect. Label merges as sum, concatenation, selection or another operation from the text. Distinguish recurrence from residual bypass by showing the next state or an explicit addition.
4. Build a role key for the whole manuscript. Start with neutral backbone, one accent for the contribution, another only when readers must track a second object. Pair color with shape, label or line style. Keep example photos or traces within their measured context. Use relative block sizes qualitatively unless numerical scale and units are supplied.
5. Produce editable vector source and render PDF or SVG. Use [the editable example](assets/audit.dot) for branching protocols. For aligned equations or time grids, use TikZ or native SVG. Read actual template column width when available. Measure effective type after scaling. Split details into a second panel when labels collide.
6. Verify the rendered figure at insertion size and in grayscale. Trace every arrow against the method, especially access to held-out data and train-only signals. Check glyphs, cropping, shared symbols and arrowheads. Confirm examples are labelled as illustrative. Deliver source, render and a caption stating the conclusion, reading order and meaning of unusual marks. For critique requests, give specific changes tied to panels instead.

## Start from a tested layout

- For receding-horizon control, edit [the time grid](assets/horizon.svg). Set the current time first. Place observations at or before it. Start each action at its execution index. Label the replan point and distinguish environment steps from solver iterations. Replace all example horizons from the manuscript.
- For an intervention or ablation, edit [the matched comparison](assets/comparison.svg). Share a node only if both variants actually share its parameters and inputs. Place the branch at the earliest true difference. Where separate runs use independently trained controllers, duplicate and align the controllers instead.
- For a screening or audit protocol, adapt [the decision graph](assets/audit.dot). An independent audit may enter the test after candidate selection. If the manuscript reuses audit data, show the reuse and remove any unsupported independence claim.

Before delivery use [the print proof procedure](references/print-proof.md). Keep axis and operation labels editable in the source. Supply a prose caption that also makes sense to a reader who cannot see hue.

For asynchronous sensing or communication, use [the event-time template](assets/message-age.svg). Record sampling, send, receipt and use as separate events. Identify the clock and units before subtracting timestamps. In the example sampling and sending coincide; separate them if the manuscript includes queueing before transmission. Connect the filter only to data available at its decision event. Show a predicted current state as a separate transformation if the method computes one.

When editing the shipped examples, run `python3 scripts/check_templates.py` from the skill root. Update expected labels when changing the meaning of an example, then inspect the rendered page for collisions.

## Evidence contract and output bundle

For a new figure, first write a compact figure specification:
- purpose and intended insertion width;
- nodes with stable IDs, roles, labels, phases and manuscript evidence pointers;
- directed edges with source, target, payload, phase and evidence;
- forbidden edges, uncertain claims and illustrative quantities.

Use the specification as the source of truth. If a scientific claim is unresolved, omit the disputed edge or mark it as unknown. Never resolve an ambiguity by inventing an experiment, result, access permission or timing value.

For training/inference separation, dual encoders, residual blocks or expanded modules, consult the additional editable examples in the [gallery](README.md). Follow [the style system](references/style-system.md). Do not copy a published figure's artwork without permission.

Deliver: editable source; vector PDF or SVG; caption; and a brief evidence/quality checklist. If rendering or visual inspection was unavailable, say so explicitly. Do not imply a successful check merely because code was generated.

For evaluation rather than production, use the [starter tasks](benchmark/README.md) and report actual results only.

## Executable compiler

For graph-shaped figures, author a JSON specification using [the v1 contract](docs/compiler.md) and [example](examples/independent-audit.json). Run `python -m paperfig validate SPEC.json`, then `python -m paperfig render SPEC.json --out NEW_DIRECTORY`. Use manuscript locations as evidence pointers and declare forbidden paths for sensitive information boundaries. Inspect the generated audit.json and rendered SVG/PDF. If the compiler reports a forbidden path, fix the scientific specification rather than weakening the constraint merely to obtain a render. For complex time grids and insets, use the hand-authored templates instead. Do not report validation or rendering success unless the commands actually ran.

## Publication visual grammar (required)

Read [the style system](references/style-system.md) and [topology taxonomy](references/layout-taxonomy.md). Choose a manuscript-specific profile from [palettes.json](references/palettes.json); freeze role mappings across figures. Keep routine backbone neutral, use light fill and darker related outlines, and encode meaning redundantly with labels, glyphs or line styles. Separate node role from edge payload semantics. Never imply quantitative size without evidence. Verify at actual insertion width in grayscale and color-vision simulations. Use the [atlas](references/atlas.md) for transfer lessons and caveats, not artwork to copy. Current CLI uses the neutral and contribution-green defaults; other profiles are manual guidance.

Use Times New Roman first for all original figures. Run the typography lint at intended insertion size and report warnings. Verify actual embedded PDF fonts before claiming exact TNR. Do not shrink labels below the project target merely to fit; simplify or split the panel.

## Publication-specific override

Read [publication quality profiles](docs/publication-quality.md) before final rendering. Keep Times New Roman for the default; for Nature standard labels explicitly use the sans-serif profile, unless the target journal specifies otherwise. Use actual manuscript insertion width and caption size, not a guessed venue default. Select `--profile` and `--palette` independently, inspect typography, geometry and PDF font inventory in audit.json; missing checks and warnings must be reported. A valid source or a successful render is not publication certification.

## Layout selection and reference retrieval

Use `python -m paperfig atlas "domain topology" --limit 5` for a local shortlist; always inspect the linked original figure before copying a design principle. For graph figures whose reading direction can change, run render with `--layout auto` to evaluate six spacing/direction candidates. Inspect selection records and use fixed layout when direction is semantically meaningful. Never alter labels or scientific edges to obtain a better geometry score. If labels remain crowded, simplify or split the panel and revalidate against the manuscript.

## Manuscript-to-figure Studio

Read [Studio documentation](docs/studio.md). Use actual venue/year instructions and insertion width. In Agent sessions, author a v1 spec using exact line quotations as evidence, then import it in Studio or run `paperfig draft MANUSCRIPT --venue VENUE --width-pt WIDTH --spec SPEC --out draft.zip`. Model planning is optional, requires explicit authorization to share manuscript text, and is disabled for Nature profile because of publisher AI restrictions. Do not claim compliance for any venue without checking its actual policy. Retain project.json for precision editing; export from the edited geometry, not by re-running Graphviz over the original spec. Inspect audit and final vector at publication scale. Never interpret exact evidence-quote matching as entailment.
