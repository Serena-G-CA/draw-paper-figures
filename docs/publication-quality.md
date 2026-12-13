# Publication-aware design and audit

Last source review: 2026-12-08. These are profiles for scientific diagrams, not a guarantee of acceptance or complete venue compliance.

| Profile | Font | Standard label size at insertion | Source and scope |
|---|---|---|---|
| default | Times New Roman | >=8 pt | Project style recommendation |
| ml | Times New Roman | >=8 pt by default; set --min-pt to actual caption size | [ICML accessibility guidance](https://icml.cc/Conferences/2024/AccessiblePapersAndTalks), [NeurIPS author guidance](https://neurips.cc/Conferences/2021/PaperInformation/Author-Guidelines); historical guidance, verify current call |
| nature | Arial | 5–7 pt for ordinary labels | [Nature figure specifications](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/), [final submission](https://www.nature.com/nature/for-authors/final-submission); panel letters have separate rules |
| ieee | Times New Roman | >=8 pt project default | [IEEE graphics guide](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/), [file formatting](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/file-formatting/); verify specific journal |

Nature single and double column widths are 89 and 183 mm (about 252 and 519 pt). Set width_pt from the actual target manuscript; the profile never silently changes it. The renderer reports size violations instead of shrinking text or claiming compliance. Nature's sans-serif profile is an explicit exception to the default Times New Roman contract. ICML, ICLR, NeurIPS, KDD and IEEE publication templates vary; the ml and ieee profiles are advisory, not a certification.

## Commands

```bash
paperfig render examples/independent-audit.json --out build/audit-ml --profile ml --palette audit
paperfig render examples/independent-audit.json --out build/audit-nature --profile nature --palette architecture
paperfig lint assets/horizon.svg --profile default --width-pt 240
```

Ten palette choices: classic, architecture, audit, control, multimodal, agent, theory, teaser, conference and monochrome. These map explicit generic node roles, not hidden inferred semantics. For graph compilation, customize a preset with `--palette 'conference:input=sky,contribution=paper_ochre'`; see [color library](color-library.md). Fine-grained semantic roles in the visual atlas are still manual. Always retain labels and shape differences; never rely on hue alone.

The audit reports declared typography, approximate text/text and text/node bounding-box overlaps and possible clipping using Graphviz JSON metrics, and actual PDF font inventory via Poppler when available. Geometry is approximate, not a glyph-level proof; unsupported/missing tools are explicitly reported. It estimates transverse edge crossings from sampled splines; tangencies, shared segments, arrowhead collisions, non-text collisions, color-vision simulation and source-manuscript truth require manual review. An SVG lint exit of zero means no detected source typography error, not publication approval. Inspect all warnings and the rendered figure at actual insertion size. In Nature mode, standard label checks do not apply to separately styled panel letters; handle those manually.

## Automated quality gate

With Poppler installed, the CLI and Studio report unexpected PDF font names in `pdf_fonts.unexpected_fonts`. The CLI flags `pdf_font_mismatch` even for embedded substitutes. Install the profile family locally and regenerate. Subset prefixes and common PostScript style names are recognized. Inspect special glyphs manually because a name match cannot verify font provenance.

Add `--strict` to the render command for CI or batch workflows. The audit records `quality_gate.status`: `issues` for detected typography, collision, clipping or embedding defects; `review` for incomplete checks, warnings or sampled edge crossings; otherwise `checks_clear`. Strict mode exits 2 for either non-clear status, but retains the complete output bundle for diagnosis. Default rendering behavior is unchanged. Rectangular node bounds are conservative proxies, especially for diamonds and cylinders. A clear gate never replaces a human print proof or manuscript verification.

## Design checklist

1. One clear scientific question per figure; choose topology before color.
2. Align shared branches, preserve true input/output ports and label merge operators.
3. Use whitespace rather than heavy boxes; emphasize the actual contribution, not arbitrary modules.
4. Use editable vector art, accessible colors and redundant encodings; inspect grayscale.
5. Keep graph evidence pointers and forbidden information paths; verify those pointers against the actual manuscript.
6. Inspect caption, panel letters, line weights, final glyphs, geometry and actual font embedding before submission.

## Multi-candidate layout (v0.4)

Use `--layout auto` to evaluate six combinations of LR/TB direction and normal/compact/spacious separation. Each base candidate can trigger one retry, raising undersized edge text from 11 to 12 source points or moving phase headings hit by sampled routes to the bottom of their clusters. The audit records both settings. The default remains fixed to the declared direction. All candidates keep the original semantic graph, node labels, phase membership and evidence. The audit lists every attempt and a deterministic lexicographic selection score prioritizing unavailable geometry, possible out-of-bounds labels, label overlap, label-node overlap, typography error count, total detected font-size violation in points, sampled spline intersections with label interiors, typography warnings, availability and count of sampled transverse edge crossings, then insertion height. These are heuristic proxies, not a visual-quality benchmark. Direction is a visual decision; only enable auto when either direction conveys the same meaning. For time grids, exact panel alignment or mathematical geometry, use the manual vector template instead. The original spec is retained; selected orientation is recorded in audit.json. Inspect all output at insertion size. The [Graphviz JSON format](https://graphviz.org/docs/outputs/json/) supplies estimated text metrics, not final glyph outlines.

The machine-readable atlas contains the existing 24 cases, with source links, figure IDs, lessons, caveats and editorial tags. `paperfig atlas "forecasting time grid" --limit 5` searches locally using lexical token matching. No new papers or figure-color measurements are claimed. 

## Whole-manuscript semantic design contract
Use `python -m paperfig.design_system MANIFEST.json --out audit.json --strict` to check two or more separate SVG files. The manifest declares a font, minimum label size, entity IDs, canonical labels, palette families, physical stroke widths and line patterns, plus each figure's relative path, insertion width and expected entities. Tag each individual semantic mark and its canonical text with `data-entity`; use explicit SVG stroke, fill, stroke-width and dash attributes. Nontrivial transforms/CSS require review. Numerical color scales have a separate namespace with units, domain and palette declarations; these are not checked against data. Untagged marks are not exhaustively checked. This is a bounded audit, not an automatic recolorer, a manuscript entailment verifier or print proof. See [the sample](../benchmark/real_papers/rounds/gencast-style/design.json).

## Bounded visual critic

`python -m paperfig.critic MANIFEST.json --out NEW_DIRECTORY --preview` reuses the semantic design audit. It retains the source and candidate SVGs, hashes, exact attribute edits and both audits; Inkscape renders equal insertion-width PNG previews. Only explicitly tagged, directly specified hex paint and positive stroke widths are normalized against the frozen contract. It refuses transformed, CSS-driven or indirect SVGs and leaves names, geometry, data, line patterns and topology unchanged. A candidate is marked as a proxy improvement only when its audit errors are a strict subset, no new warnings occur and requested previews render. This does not imply all errors are fixed or aesthetic quality improved. Inspect both rendered outputs, data and scientific semantics manually. See the [fault-injection demonstration](../benchmark/critic_demo/design.json).
