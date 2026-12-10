# Round 06 — Two-way mask decoder and output heads

Reference: Kirillov et al., Segment Anything, [arXiv:2304.02643](https://arxiv.org/abs/2304.02643), Appendix A, Fig. 14, and [ICCV supplement](https://openaccess.thecvf.com/content/ICCV2023/supplemental/Kirillov_Segment_Anything_ICCV_2023_supplemental.pdf), §B. Visually inspected the original figure embedded in the author's supplied reference document (p. 5); direct arXiv PDF opening failed. The public indexed method and supplement corroborate the four decoder steps and output heads. Known development case, not blind.

| Gap in prior diagrams | Transferable improvement |
|---|---|
| Bidirectional arrow obscures which representation changes | Separate token and image lanes; label K,V context and Q-side update |
| Repeated layers create excessive visual density | Repeat a complete four-operation block with explicit count |
| Parent output lacks internal computation | Separate mask-token MLP and upsampled image dot product from IoU-token MLP |
| Detail colors drift from overview | Keep image blue, tokens purple, mask-related output heads amber |

Default two repeats follows SAM; 1–8 is a schematic parameter, not a claim about SAM variants. The final token-to-image attention is outside the repeated block. The drawing omits residual connections, normalization, positional encodings, exact tensor dimensions and implementation detail. The two panels share named representations but are not yet an automatically composable parent/detail layout. The original figure is not redistributed.

Local four unit tests passed (including all repeat counts, order, SVG metadata and invalid inputs); tests use standalone module import locally and package import in the repository. SVG and PDF rendered, inspected color and grayscale, corrected label/line overlap and dot-product routing. PDF embeds Tinos rather than actual Times New Roman. 480 pt schematic width, not verified original insertion size. No independent rating or visual-quality gain claim. Remaining limitations: exact tensor dimensions, residuals and positional encodings, generalized nested layout engine and held-out transfer test.

Reproduce:
```sh
python -m paperfig.decoder_layout decoder.svg --repeats 2
python -m unittest discover -s tests -p test_decoder_layout.py -v
inkscape decoder.svg --export-type=pdf --export-filename=decoder.pdf
```
