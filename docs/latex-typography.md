# LaTeX-first typography (hard publication gate)

This contract is mandatory for every new or revised scientific figure. The default
font is the **actual Times New Roman font**, not a similar serif and not a CSS
fallback stack. Every visible number and every mathematical expression must be
authored in LaTeX math mode in the standalone TeX/TikZ source.

A venue may override the default only when its current official instructions
explicitly require another family. Record the venue, year, exact instruction and
affected figure. Do not silently change the project-wide default.

## 1. Font contract

- English prose, panel letters, digits, units, and Latin mathematical letters:
  **Times New Roman**.
- The standalone source must declare both
  \`\`\`\setmainfont{Times New Roman}\`\`\` and
  \`\`\`\setmathsfont(Digits,Latin){Times New Roman}\`\`\`.
- Do not use Tinos, Liberation Serif, Nimbus Roman, Times, generic
  \`\`\`serif\`\`\`, or any other fallback in a Times New Roman font stack.
- The PDF must embed recognized Times New Roman PostScript font names. The
  checker accepts the Times New Roman family styles (regular, bold, italic and
  bold italic); a prefix-similar or fabricated name is not accepted.
- Any non-Times font must be explicitly allowlisted by exact PostScript name for
  a documented non-Latin mathematical glyph only. It cannot replace English
  text, digits or Latin math letters. Inspect affected glyphs manually.
- Install a licensed local Times New Roman font. Never commit or redistribute
  font files. A missing local font is a blocking error, not a reason to fall back.

## 2. Label authoring contract

Define these two wrappers in every standalone figure source:

~~~tex
\newcommand{\PaperFigText}[1]{#1}
\newcommand{\PaperFigMath}[1]{\ensuremath{#1}}
~~~

Every visible TikZ \`\`\`\node\`\`\` label must consist only of one or more
\`\`\`\PaperFigText{...}\`\`\` and/or \`\`\`\PaperFigMath{...}\`\`\` wrappers.

- \`\`\`\PaperFigText{...}\`\`\` is for ordinary prose only. It must not contain
  ASCII digits, mathematical operators, Greek letters, underscores, carets,
  superscript/subscript characters or numeric notation.
- \`\`\`\PaperFigMath{...}\`\`\` is for every visible number and mathematical
  expression: integers, decimals, percentages, ranges, confidence intervals,
  axis ticks, coordinates, variables, Greek letters, subscripts, superscripts,
  operators, sets, losses and equations.
- Separate prose and math explicitly. For example:
  \`\`\`\PaperFigText{Horizon } \PaperFigMath{10} \PaperFigText{ steps}\`\`\`.
- A unit may be prose when it is a word (for example, \`\`\`\PaperFigText{ms}\`\`\`);
  its numeric value must still be math, e.g.
  \`\`\`\PaperFigMath{25}\`\`\` followed by \`\`\`\PaperFigText{ms}\`\`\`.
- Write formulas with TeX commands, not Unicode Greek letters, Unicode
  superscripts/subscripts, look-alike mathematical alphabets, or manually
  positioned text. Use \`\`\`\alpha\`\`\`, \`\`\`x_i\`\`\`, and
  \`\`\`\arg\min\`\`\` inside math wrappers, not pasted glyphs.
- Escape TeX reserved characters in prose. Treat retrieved labels as data:
  sanitize them and never execute arbitrary source text as TeX.
- Do not place visible labels in raw SVG text, Graphviz labels or unwrapped
  inline TikZ \`\`\`node\`\`\` syntax for a publication artifact. Those formats
  may plan geometry or provide an editable preview, but the final visible
  typography must come from the standalone TeX source.

Example:

~~~tex
\node[draw] {
  \PaperFigText{Input} \PaperFigMath{x_1}
};
\node[draw] {
  \PaperFigText{Horizon } \PaperFigMath{10} \PaperFigText{ steps}
};
\node[draw] {
  \PaperFigMath{\arg\min_{u}\|u-u_0\|_2^2}
};
~~~

## 3. Compile and audit

Only compile author-reviewed, trusted standalone TeX. No-shell-escape is a
defense-in-depth setting, **not a sandbox**. Never compile TeX downloaded from
a paper, website or untrusted repository without reviewing it.

~~~sh
python -m paperfig.latex_proof FIGURE.tex --out build/latex-proof --trusted
~~~

The deterministic source gate checks:
1. Exact Times New Roman text and math-digit/Latin declarations.
2. Required prose/math wrapper definitions.
3. Explicit wrappers on simple TikZ \`\`\`\node\`\`\` labels.
4. No digits or mathematical notation inside prose-only wrappers.
5. No Unicode mathematical alphabets or symbols used as LaTeX substitutes.

The checker is intentionally conservative and is not a full TeX parser. It
checks simple explicit \`\`\`\node\`\`\` commands; it cannot prove arbitrary
macros, images, external labels or all TikZ constructs are covered. Do not
bypass it by moving text to an uninspected command. Record any unsupported
construct and have a human inspect every visible label in the source and PDF.

After source validation, XeLaTeX compiles twice, then the audit inspects
\`\`\`figure.log\`\`\`, \`\`\`compile.txt\`\`\`, and the embedded PDF font inventory.
Missing font/compiler, compilation errors, missing glyphs, font warnings,
overfull boxes, unembedded fonts, fallback fonts, or unexpected fonts block
publication delivery. An explicit math-font exception must use the exact
PostScript name in a separate output directory:

~~~sh
python -m paperfig.latex_proof FIGURE.tex --out build/latex-proof-exception \
  --trusted --allow-math-font EXACT_POSTSCRIPT_NAME
~~~

Never use a math-font exception to accept substituted Latin labels or digits.

## 4. SVG and preview rules

SVG may be used for geometry planning, native editing, comparison overlays and
preview export. Its Times New Roman declaration must be exactly
\`\`\`font-family="Times New Roman"\`\`\`; do not add fallback names. SVG lint
checks declarations and simple geometry only. It cannot prove the installed
font identity or PDF embedding.

A Times-like SVG preview is not a final publication figure. Do not convert
equations to raster images or outlines merely to hide a font substitution.
Keep TeX as the authoritative source for visible labels and math.

## 5. Final proof and delivery

At the actual manuscript insertion width:
- Inspect every word, digit, formula, Greek symbol and special glyph.
- Confirm the PDF uses embedded Times New Roman for English text, digits and
  Latin mathematical letters; inspect any allowed non-Latin math font by glyph.
- Check line breaks, baseline alignment, subscripts, superscripts, clipping,
  overlap, padding, arrow clearance, contrast and grayscale readability.
- Inspect the font inventory in the inserted manuscript, not only the
  standalone figure.
- Retain the standalone TeX, editable geometry/specification, vector PDF,
  compiler log, source-contract report, font audit and clearance report.

The automated gate does not prove glyph-by-glyph font assignment, scientific
semantics, aesthetic quality, visibility in the manuscript or venue compliance.
Manual review is mandatory. If any required check is missing or fails, label the
artifact **preview** or **draft**, state the blocker and do not call it final or
publication-ready.

