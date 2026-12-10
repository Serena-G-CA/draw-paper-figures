# Contributing

Contributions are welcome: reusable vector templates, figure-specific lessons, and reproducible quality checks.

- Keep original artwork editable and avoid copying third-party figures without permission.
- Link the original paper and identify the figure number; explain both the useful convention and its limitations.
- Add a schematic template's expected text labels to the validation script and run `python scripts/check.py` from the root.
- For benchmark additions, include a self-contained prompt, required relationships and explicit forbidden claims. Do not report unrun comparisons.
- In a pull request, include a rendered preview and a short scientific/visual review. Preserve the MIT license for original contributions.

Compiler changes must include positive and negative tests. Run `python -m unittest discover -s tests -v` with Graphviz installed to include the render integration test. Do not weaken forbidden-path checks to make a broken example pass.

Run `python scripts/check.py typography` and supply proof at actual insertion width. Original figures must request Times New Roman first; do not redistribute font files.

## Reference-driven development

Freeze the baseline source and raster preview before revealing the target reference when possible. Record exposure, keep failures, and compare scientific accuracy separately from visual grammar. Convert observations into reusable rules and regression tests. Use the [development protocol](benchmark/real_papers/README.md) and [recipes](docs/reference-driven.md). For independent testing, freeze model, skill and budgets, use a sealed paper-family split, retain all attempts, and collect independent paired ratings according to [the benchmark protocol](benchmark/README.md#sealed-real-paper-evaluation). Development cases and self-ratings are not held-out evidence. Preserve historical artifacts and add separate revisions rather than overwriting frozen baselines.
