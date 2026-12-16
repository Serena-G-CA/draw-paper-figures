# PaperFig agent workflow

This document defines the operational sequence for agents using PaperFig. The skill is a workflow contract, not a prompt to decorate an already chosen diagram.

## Gate 0 — Route the request

Classify the requested output before drawing:

- Use PaperFig for explanatory scientific diagrams: method overviews, architectures, mechanisms, control loops, mathematical geometry, evidence protocols and multi-panel narratives.
- Use data-driven plotting for numerical charts whose marks encode supplied observations, estimates, uncertainty or fitted values.
- Use a sourced image or a clearly labeled schematic when real visual evidence is required. Never synthesize photographs, experimental observations, trajectories or measured values.
- If the source material or intended output is missing, ask for the single detail that blocks a faithful result.

## Gate 1 — Build an evidence ledger

Read the relevant methods, equations, caption, results and existing figure. Record:

| Field | Required content |
|---|---|
| Claim | One falsifiable or interpretable statement the figure should communicate |
| Evidence | Exact source passage, equation, table, figure or author-confirmed fact |
| Object | State, set, tensor, operator, trajectory, constraint, dataset or measured observation |
| Relation | Data, control, parameter, feedback, temporal, geometric or causal relation |
| Status | Measured, derived, author-specified, illustrative or unknown |
| Protection | Training/inference boundary, access restriction, uncertainty, unit or forbidden path |
| Omission | Why omitted detail cannot change interpretation, and where it is documented |

Keep source-backed facts separate from design assumptions. A line quotation proves only that the words occur in the source; it does not prove entailment or scientific correctness.

For graph specifications, give every node and edge a precise evidence pointer. Prefer line-anchored quotations when the manuscript is extractable. Run:

~~~sh
paperfig validate SPEC.json
paperfig evidence SPEC.json MANUSCRIPT.pdf
paperfig evidence SPEC.json MANUSCRIPT.pdf --strict
~~~

The evidence command checks literal line-anchored quotations against extracted text. Strict mode blocks delivery when any node or edge quotation is unmatched. For references that cannot be represented as line quotations (for example, a figure panel or an equation image), retain a precise page/section pointer and document the limitation; do not invent a matching quotation.

## Gate 2 — Choose the scientific representation

Before choosing color or renderer, state the figure's main claim and the relation that must be visible.

| Claim structure | Candidate visual form |
|---|---|
| Dependency or information transfer | Directed graph with typed edges |
| Time, rollout or delayed feedback | Shared time axis, aligned action/observation grid |
| Set matching or assignment | Explicit sets, matrix, correspondence marks |
| Tensor or feature provenance | Rank-aware tensor glyphs and aligned axes |
| Continuous dynamics | State-space curves, vector fields and evaluation locations |
| Feasibility or safety | Correct state, workspace or input coordinates and boundaries |
| Statistical evidence | Actual data, uncertainty and matched comparison scales |
| Multi-panel argument | One focal claim, matched supporting panels and explicit reading order |

Create two materially different compositions at the same insertion width. One may be a conventional aligned layout; the other should express the scientific relation directly. Choose based on readability and preserved meaning, not novelty or visual complexity. Retain required symmetry, shared axes and comparable scales.

## Gate 3 — Compose and render

- Prefer existing renderers and reusable glyphs. Add a new renderer only when the existing grammar cannot represent the scientific object without distortion.
- Keep one visual focal point. Use semantic color, concise labels, consistent identity and restrained decoration.
- Preserve direction, payload, units, temporal order, phase boundaries, uncertainty, access restrictions and all source-supported exclusions.
- Use actual data only for empirical panels. Label synthetic or illustrative content visibly and keep it out of claims about performance.
- Keep source text editable. Do not rasterize labels or equations to bypass typography checks.
- **Typography is a hard contract:** English text, panel letters, digits, units and Latin math letters use actual Times New Roman. Do not specify a fallback stack or substitute font.
- Every visible number and mathematical expression—including axis ticks, percentages, coordinates, indices, exponents and numeric annotations—must be LaTeX math in the standalone TeX/TikZ source. Use \`\`\`\PaperFigMath{...}\`\`\` for numbers/math and \`\`\`\PaperFigText{...}\`\`\` for prose-only labels. Never put digits or mathematical notation in a prose wrapper.
- Every visible TikZ \`\`\`\node\`\`\` label must use the explicit wrappers defined in [the typography contract](latex-typography.md). Raw SVG labels and unwrapped TikZ labels are preview-only, not final publication typography.

For graph-shaped figures, use the validated specification and deterministic compiler. For spatial, mathematical or multi-panel figures, use the native vector modules or hand-authored SVG when they better preserve the relation. The final publication source remains standalone TeX/TikZ.

## Gate 4 — Publication proof

Set the exact insertion width from the target manuscript. Use the current venue/year instructions, not an assumed universal conference standard.

~~~sh
paperfig render SPEC.json --out build/figure --layout auto --strict
paperfig proof build/figure/figure.svg --width-pt 240 --strict-clearance
python -m paperfig.latex_proof FIGURE.tex --out build/latex-proof --trusted
~~~

Replace 240 with the real insertion width. Use fixed direction when orientation carries meaning; enable automatic orientation only when both directions are scientifically equivalent.

The LaTeX proof gate must pass before a new figure is called publication-ready:
- The source declares exact Times New Roman for text and for math digits/Latin letters.
- Every visible TikZ node label is explicitly classified with the prose/math wrappers.
- Numbers and mathematical notation occur only in LaTeX math wrappers; Unicode mathematical look-alikes are rejected.
- XeLaTeX compiles without missing glyphs, font warnings or overfull boxes.
- The PDF font inventory confirms embedded Times New Roman PostScript names. No Tinos, Liberation Serif, Nimbus Roman, Times or generic serif fallback is accepted.
- Any documented non-Latin math-symbol font exception is exact-name allowlisted and manually checked glyph by glyph; it cannot replace Latin text or digits.

The source checker is a deterministic guardrail for simple TikZ nodes, not a complete TeX parser. Manually inspect all visible labels, glyph assignments, the final PDF at actual size and grayscale, and the font inventory in the inserted manuscript. Missing tools, font substitution, incomplete checks, clipping, overlap or unreviewed warnings are blockers—not passes. A preview may be delivered only when clearly labeled as non-final.

## Gate 5 — Critique without corrupting content

Use the visual critic only as an optional bounded assistant. External model requests require explicit consent. Send only the minimum preview and metadata required. Preserve baseline, all candidates, hashes and failures. Do not allow an image model to rewrite labels, values, topology, evidence or mathematical semantics. A proxy improvement or model preference is not a publication-quality certificate.

## Gate 6 — Learn from published figures (conditional)

Run this gate whenever the task is to improve PaperFig, study top-conference figure design, or add a renderer. It is not required for an ordinary one-off figure request.

1. Select a paper family and exact figure/version. Record the venue, year, figure number, page, source URL, target insertion width and any known exposure.
2. Before opening the target artwork, read only the manuscript text needed to understand the claim. Generate and freeze a first-pass editable figure, preview, input evidence, Skill commit, renderer version and hashes. If the figure has already been seen, mark the run **post-reveal** and do not call it blind.
3. Inspect the exact original figure. Compare scientific fidelity separately from visual grammar. Record evidence-based gaps in hierarchy, reading order, density, alignment, proportions, whitespace, typography, color semantics, annotations, asset provenance and publication fit.
4. For every material gap, record severity, reference observation, first-pass failure, corrective rule, regression test and remaining limitation in a structured gap ledger. Preserve both baseline and revised sources; never optimize pixel similarity at the expense of meaning.
5. Re-render at the same insertion width and inspect color, grayscale and legibility. Add tests that fail if the learned rule regresses. Never invent source data or claim that a manually transcribed schematic is a runtime trace.
6. Apply the proposed rule to a different paper family before claiming transfer. Keep development, blind evaluation and independent human ratings separate. Do not store third-party figure pixels without permission.

The [reference-driven protocol](reference-driven.md) and [real-paper benchmark](../benchmark/real_papers/README.md) define the required artifacts and evaluation limits.

## Delivery contract

Return the editable source (LaTeX/TikZ plus SVG or the relevant native source), vector PDF, standalone caption, evidence report, compiler audit and a short manual-review record. Identify illustrative elements, unavailable checks, venue exceptions and unresolved scientific questions. Never claim a clean proof, independent benchmark gain or scientific correctness unless the corresponding evidence exists.

## Evaluation integrity

Development examples are for iteration. They are not held-out evidence. Freeze the skill and model before evaluation; split by paper family, including related versions; use equal budgets and tools; retain failed generations; randomize artifacts; use at least two independent reviewers; report disagreement, failure rates and paper-level paired uncertainty. Do not tune on sealed cases or count repeated generations as independent papers.
