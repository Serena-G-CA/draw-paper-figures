# Print proof

1. Read the actual insertion width from the manuscript class or layout. The two SVG templates are 240 pt wide. A label drawn at 8 pt and inserted at 210 pt width prints at 7 pt (8 × 210 / 240). Increase labels or split panels if that impairs legibility.
2. Export with Inkscape and inspect the PDF page dimensions and text layer. Run from the repository root:

   ```sh
   inkscape assets/horizon.svg --export-type=pdf --export-filename=horizon.pdf
   pdfinfo horizon.pdf
   pdftotext -layout horizon.pdf -
   pdftoppm -singlefile -gray -scale-to 900 -png horizon.pdf horizon-gray
   ```

3. Inspect the grayscale proof and the final manuscript page. At each fork, read the two destinations aloud. Follow dashed edges and confirm their meaning is defined. Check arrows terminate at the intended box. Check subscripts and minus signs, including in PDF text extraction. A legible text layer alone cannot detect collisions.
4. For a revision, compare old and new against the same list of inputs, branches and outputs. Record intentional scientific changes separately from moved labels. If the manuscript leaves a quantity unknown, use its named symbol or omit the dimension.

Run the typography lint at actual insertion width; inspect `pdffonts figure.pdf` for font names and embedding. A source declaration is not proof of actual font use.
