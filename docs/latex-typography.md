# LaTeX-first figure typography (mandatory delivery contract)

For new or revised scientific figures use **actual Times New Roman** for English
labels, panel letters, numbers, units, and Latin mathematical variables. Use
editable standalone LaTeX/TikZ for final artwork; DOT/SVG may still be used to
plan geometry or as a secondary editable artifact, but raw SVG Unicode is not a
substitute for compiled TeX labels. Preserve the official venue's explicit font
requirements (e.g. Nature) as a documented exception, never silently override them.

## Author and compile

- Write English labels and ASCII digits/Latin letters in TeX source. Use text mode
  for ordinary English, upright numbers and units, and math mode for variables,
  subscripts, superscripts and operators. Examples:
  `Input $x_1$`, `$w_{tj}$`, `$10^{-3}$`, `95%`,
  `$t=1,ldots,T$`, `$operatorname{softmax}(z)$`.
  Avoid pasted Unicode mathematical alphabets, look-alike digits, manually
  positioned fake subscripts and rasterized equations. Escape TeX reserved
  characters in text; do not turn arbitrary retrieved labels into executable TeX.
- Start with [the standalone example](../examples/latex-typography.tex).
  XeLaTeX + mathspec maps text, digits and Latin math letters to Times New Roman.
  Times New Roman is not a complete OpenType math font; other mathematical
  symbols may need a separately documented, explicitly allowed font. Do not
  substitute Tinos, Liberation Serif or Times-like fonts and call them TNR.
  Install licensed Times New Roman locally; never bundle font files.
- Compile locally from trusted, reviewed standalone source with no shell escape.
  The command is **not a sandbox**. Do not run third-party or untrusted TeX.
  Supply all dependencies in the standalone source or installed TeX packages;
  relative external assets are not copied by this checker.

```sh
python -m paperfig.latex_proof examples/latex-typography.tex --out build/latex-proof --trusted
```

Inspect audit.json, compile.txt, figure.log and figure.pdf. If a needed non-Latin
math symbol uses another embedded font, verify the glyph in the PDF and rerun
with an explicit `--allow-math-font EXACT_POSTSCRIPT_NAME` in a new output
directory. Never use that exception to accept substituted Latin labels. A
missing font, compiler, failed compilation, missing glyph, font warning, or
unexpected/unembedded PDF font blocks delivery; do not weaken the check to pass.
A fallback-only build is a labeled preview, not the final figure.

## Final proof

At actual insertion size inspect every rendered label, math symbol, digit,
alignment, text clearance, arrow, and clipping. Confirm the font inventory in
the inserted manuscript too. The automated gate checks compilation/logs and
font names/embedding, not per-glyph font assignment, semantic accuracy,
visibility, or exact typography in the surrounding manuscript. Keep the
standalone TeX, vector PDF, audit and editable geometry; disclose any exception
or unperformed check. Keep existing SVG/Graphviz preview and benchmark workflows
available; this requirement governs new publication delivery, not historical
fixtures.
