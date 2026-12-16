# Changelog

## Unreleased
- v0.5.5: extend schedule timelines with source-supported event labels, per-panel metrics, configurable tick spacing/axis wording/legend labels, barrier keys and compact guide-free layouts; add a reproducible NeurIPS 2026 TokenRouter Figure 4 gap-analysis case and mandatory cross-paper transfer guidance. The case is post-reveal development, not a blind or held-out result.
- v0.5.4: rewrite the Agent Skill as an evidence-to-publication stage-gated workflow; add local-link/duplication/required-content checks for SKILL.md; add a manuscript evidence CLI that reports literal quote coverage and can block on unmatched node/edge quotations. This verifies quotations, not entailment or scientific truth.
- Extend sealed benchmark scoring with pairwise ordinal reviewer agreement, per-criterion summaries, paper-level descriptive bootstrap intervals, stricter manifest/run/rating validation, and CI checks for the real-paper development corpus. No held-out performance claim is added.
- Refine the vector overview, palette sheet and Studio visual hierarchy; add a responsive drawing workspace with visible keyboard focus and a restrained publication rendering style.
- Add conservative label/node collision checks, font-size violation magnitude in layout ranking, and an opt-in strict quality gate with retained diagnostic bundles. Extend paired benchmark metrics and regression tests.
- Unify author and developer documentation under `docs/`, with taxonomy and print proof in the design guide. Consolidate routing and label placement in one geometry module and regression suite. CLI commands and figure specifications are unchanged.
- Consolidate four repository checks into `scripts/check.py`; centralize design and compiler palettes in packaged `paperfig/palettes.json`, reuse contrast calculation, and expand edge-label candidate positions to fix the failing collision regression.
- Streamlined bilingual documentation and Agent Skill; refreshed the vector overview. Reuse the typography audit for compiler size reporting, remove the obsolete route midpoint helper and unused imports, and preserve all existing CLI commands.
- v0.5.3: reference-based node alignment, size matching, fit-width zoom, keyboard undo/redo, deterministic automatic label placement and collision diagnostics, cylinder storage symbol, regression tests.
- v0.5.2: executable paired layout stress test, three additional synthetic graph fixtures, complete audit bundles, paired metrics and CI integration.
- v0.5.1: bounded orthogonal obstacle detours for automatic Studio routes, transverse edge-crossing diagnostics in Studio and Graphviz layout ranking, and routing regression tests.
- v0.5.0 preview: local Studio, manuscript import, optional consented evidence-grounded model planning, editable point-coordinate project, node/edge inspector, SVG/PDF/PNG bundles, publication and evidence audits, CLI draft/export.
- v0.4.0: six-candidate optional layout search, deterministic quality ranking, auditable selection, packaged searchable 24-case atlas, tighter Nature minimum validation, and font inventory details.
- v0.3.0: publication profiles, nine executable generic-role palettes, SVG lint CLI, approximate Graphviz label geometry audit and PDF font inventory; publication source notes and regression tests.
- Times New Roman-first typography for original diagrams and compiler; source font/size lint, regression tests and audit integration.
- Four caption-verified cases; atlas now 24 papers / 30 figure references, with domain × topology cross-index.
- Seven original contrast-checked color families, seven paper profiles, twelve diagram topologies; categorized atlas (20 papers / 26 figure references); refreshed shipped diagrams and compiler colors.
- Versioned JSON Schema, explicit evidence index in audit output, packaging smoke test and CI-generated vector bundles.
- Installable Python figure compiler, strict specification validation, reachability checks, automatic DOT/SVG/PDF rendering and insertion-size audit.
- Two executable example specifications and compiler unit/integration tests.
- English-first README and preserved Chinese documentation.
- Four new editable schematic templates and an overview graphic.
- Evidence contract, visual style guide, contribution and citation files.
- Graphviz semantic consistency check and expanded rendering checks.
- Twelve synthetic evaluation tasks and task schema validation.
- GitHub Actions template validation workflow.

## Unreleased — final development rounds

- Add bounded semantic SVG style repair with immutable before/after artifacts, equal-width previews and audit comparison (Round 29).
- Add sealed paper-family paired-review inventory and descriptive scoring; independent real-paper results remain pending (Round 30).
- Shorten the main Skill by moving preserved scientific recipes to `docs/reference-driven.md`; share JSON and panel text-glyph helpers.
