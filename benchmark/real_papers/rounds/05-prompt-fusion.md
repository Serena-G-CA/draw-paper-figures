# Round 05 — SAM prompt fusion and candidate masks

Reference: Kirillov et al., [Segment Anything, ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf), Fig. 4 and §3. Visual comparison used the author's previously supplied reference study, p. 5, containing the original Fig. 4; public indexed text corroborated the architecture. Direct web PDF rendering was unavailable. This is a development case, not a blind or paired generation evaluation.

| Gap in generic block diagrams | Transferable change |
|---|---|
| Image encoder and prompts appear to rerun together | Explicit cached image embedding, separate per-prompt paths |
| Dense and sparse information appear to use identical fusion | Explicit additive dense fusion and independent sparse-token decoder port |
| Generic outputs hide segmentation ambiguity | Candidate mask glyphs paired with score labels |
| Input provenance lost at fusion | Consistent role palette, labeled paths and merge operator |

One to four candidate glyphs are supported as an illustrative layout parameter; default three follows the ambiguity example, not a claim about all SAM execution modes. The mask glyphs are synthetic and scores are placeholders, not predictions. Text prompting is marked exploratory. No exact tensor sizes, absent-prompt behavior, decoder attention internals or measured compute ratios are claimed. Original figure's photographic inputs, visual prompt examples and real mask overlays are not reproduced.

Local four unit tests passed: edge routing, output identity/count, invalid inputs, determinism. Package import adjusted for repository tests; CI pending. Vector PDF and SVG rendered; initial label/line overlap corrected and grayscale inspected. PDF embeds Tinos (not exact Times New Roman). 480 pt is a chosen schematic width, not verified original insertion size. No independent visual-quality or held-out improvement score.

Reproduce:
```sh
python -m paperfig.prompt_fusion fusion.svg --candidates 3
python -m unittest discover -s tests -p test_prompt_fusion.py -v
inkscape fusion.svg --export-type=pdf --export-filename=fusion.pdf
```

Next: SAM decoder detail (supplementary figure or arXiv Fig. 14), bidirectional image-token attention, repeated blocks and parent/detail interface consistency.
