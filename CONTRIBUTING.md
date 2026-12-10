# Contributing

Contributions are welcome: reusable vector templates, figure-specific lessons, and reproducible quality checks.

- Keep original artwork editable and avoid copying third-party figures without permission.
- Link the original paper and identify the figure number; explain both the useful convention and its limitations.
- Add a schematic template's expected text labels to the validation script and run `python scripts/check.py` from the root.
- For benchmark additions, include a self-contained prompt, required relationships and explicit forbidden claims. Do not report unrun comparisons.
- In a pull request, include a rendered preview and a short scientific/visual review. Preserve the MIT license for original contributions.

Compiler changes must include positive and negative tests. Run `python -m unittest discover -s tests -v` with Graphviz installed to include the render integration test. Do not weaken forbidden-path checks to make a broken example pass.

Run `python scripts/check.py typography` and supply proof at actual insertion width. Original figures must request Times New Roman first; do not redistribute font files.
